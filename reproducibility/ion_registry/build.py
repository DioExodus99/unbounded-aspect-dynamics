"""Assign chemical families from source records without assigning parent-cluster ancestry."""
import argparse
import csv
import gzip
import hashlib
import io
import json
import re
import zipfile
from collections import Counter,defaultdict
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
BUCKETS={
 "A+":"Atomic cations","A-":"Atomic anions","P+":"Polyatomic cations","P-":"Polyatomic anions",
 "U+":"Cations of unspecified atomicity","U-":"Anions of unspecified atomicity",
 "I?":"Ions and ion classes of unresolved sign","Z0":"Zwitterions and internally charge-balanced classes",
 "X0":"Net-zero entries under an ion class, for review","X?":"Charge and ontology disagree, for review"}
COLUMNS=("source","record","name","chemical_family","charge","formula_or_element","named_families","source_basis","parent_cluster")
ELEMENTS=set("H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe Cs Ba La Ce Pr Nd Pm Sm Eu Gd Tb Dy Ho Er Tm Yb Lu Hf Ta W Re Os Ir Pt Au Hg Tl Pb Bi Po At Rn Fr Ra Ac Th Pa U Np Pu Am Cm Bk Cf Es Fm Md No Lr Rf Db Sg Bh Hs Mt Ds Rg Cn Nh Fl Mc Lv Ts Og".split())


def digest(path):
    h=hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda:f.read(1024*1024),b""):h.update(chunk)
    return h.hexdigest()


def ontology(path):
    terms={};version=""
    with gzip.open(path,"rt") as f:
        term=None
        for line in f:
            line=line.rstrip("\r\n")
            if line.startswith("data-version: "):version=line[14:]
            if line.startswith("[") or not line:
                if term and "id" in term and not term.get("obsolete"):
                    terms[term["id"]]=term
                term={"parents":[]} if line=="[Term]" else None
            elif term is not None:
                if line.startswith("id: CHEBI:"):term["id"]=int(line[10:])
                elif line.startswith("name: "):term["name"]=line[6:]
                elif line.startswith("is_a: CHEBI:"):term["parents"].append(int(line.split()[1].split(":")[1]))
                elif line=="is_obsolete: true":term["obsolete"]=True
                elif line.startswith('property_value: chemrof:charge '):
                    match=re.search(r'"([+-]?\d+)"',line)
                    if match:term["charge"]=int(match.group(1))
                elif line.startswith('property_value: chemrof:generalized_empirical_formula '):
                    term["formula"]=line.split('"',2)[1]
        if term and "id" in term and not term.get("obsolete"):terms[term["id"]]=term
    assert version
    for i,v in terms.items():
        if not v.get("name"):v["name"]=f"CHEBI:{i} (source name unlisted)"
    return version,terms


def closure(terms):
    children=defaultdict(set)
    for i,v in terms.items():
        for parent in v["parents"]:children[parent].add(i)
    names={v["name"].lower():i for i,v in terms.items()}
    def descendants(root):
        if root not in names:return set()
        pending=[names[root]];done=set()
        while pending:
            k=pending.pop()
            if k not in done:
                done.add(k);pending.extend(children[k]-done)
        return done
    return {s:descendants(s) for s in ("cation","anion","ion","zwitterion","monoatomic ion",
                                        "monoatomic cation","monoatomic anion","polyatomic ion","polyatomic cation","polyatomic anion")}


def formula_size(formula):
    # Count only fully parsable empirical formulae; retain indeterminate group labels.
    if formula in ("D","T"):return "A"
    normalized=re.sub(r"\[(?:\d+)([A-Z][a-z]?)\]",r"\1",formula)
    tokens=re.findall(r"([A-Z][a-z]?)(\d*)",normalized)
    if not tokens or "".join(a+b for a,b in tokens)!=normalized or not all(a in ELEMENTS for a,b in tokens):
        return "U"
    return "A" if sum(int(n or 1) for _,n in tokens)==1 else "P"


def designation(i,v,sets):
    charge=v.get("charge")
    in_c=i in sets["cation"];in_a=i in sets["anion"];in_z=i in sets["zwitterion"]
    in_i=i in sets["ion"] or in_a or in_c
    if not(charge or in_i or in_z):return None
    if (charge is not None and ((charge<0 and in_c) or (charge>0 and in_a))) or (in_a and in_c):
        return "X?"
    if charge==0:
        if in_z:return "Z0"
        return "X0"
    if charge is None and in_z and not in_i:return "Z0"
    sign=("+" if charge>0 else "-") if charge is not None else ("+" if in_c else "-" if in_a else "")
    if not sign:return "I?"
    size=formula_size(v.get("formula",""))
    if size=="U":
        if any(i in sets[k] for k in ("monoatomic ion","monoatomic cation","monoatomic anion")):size="A"
        elif any(i in sets[k] for k in ("polyatomic ion","polyatomic cation","polyatomic anion")):size="P"
    return size+sign


def write_tsv(out,columns,data,compressed=False):
    data=list(data)
    buff=io.StringIO(newline="")
    w=csv.writer(buff,delimiter="\t",lineterminator="\n");w.writerow(columns);w.writerows(data)
    content=buff.getvalue().encode()
    out.write_bytes(gzip.compress(content,mtime=0) if compressed else content)


def build(obo,nist,out):
    out.mkdir(parents=True,exist_ok=True)
    version,terms=ontology(obo);sets=closure(terms)
    assert all(sets[k] for k in ("ion","cation","anion","zwitterion"))
    counts=Counter();group_counts=Counter();names={};rows=[]
    for i,v in sorted(terms.items()):
        family=designation(i,v,sets)
        if family is None:continue
        charge=v.get("charge","");members=[]
        for parent in sorted(set(v["parents"])):
            if parent in terms:
                key=f"CHEBI:{parent}";names[key]=terms[parent]["name"];members.append(key)
        if not members:
            key="registry:"+family;names[key]=BUCKETS[family];members=[key]
        for key in members:group_counts[key]+=1
        basis="recorded charge" if charge!="" else "ontology"
        if family.startswith("X"):basis+="; review"
        rows.append(("ChEBI",f"CHEBI:{i}",v["name"],family,charge,v.get("formula",""),"|".join(members),basis,"unassigned"))
        counts["ChEBI",family]+=1
    neutral=0;end=False;seen=set()
    with nist.open() as f:
        for r in csv.DictReader(f,delimiter="\t"):
            if r["At. num"]=="Notes:":end=True
            if not r["At. num"].isdigit():continue
            z=int(r["At. num"]);c=int(r["Ion Charge"])
            if c==0:neutral+=1;continue
            assert c>0 and (z,c) not in seen
            seen.add((z,c))
            el=r["Sp. Name"].split()[0];assert el in ELEMENTS
            key=f"ASD:{el}:cations";names[key]=el+" atomic cations";group_counts[key]+=1
            value=r["Ionization Energy (a) (eV)"]
            mark=(r["Prefix"] or "")+(value or "")+(r["Suffix"] or "")
            basis="ASD spectroscopic stage; IE "+(mark+" eV" if value else "unlisted")
            rows.append(("NIST ASD",f"ASD:{z}:+{c}",r["Sp. Name"],"A+",c,el,key,basis,"unassigned"))
            counts["NIST ASD","A+"]+=1
    assert end and seen
    # Smaller files are downloadable individually; the lookup scans them transparently.
    pieces=[]
    for source,stem in (("ChEBI","chebi"),("NIST ASD","nist")):
        selected=[r for r in rows if r[0]==source]
        for i in range(0,len(selected),2500):
            f=out/f"{stem}-{i//2500+1:03d}.tsv.gz";block=selected[i:i+2500]
            write_tsv(f,COLUMNS,block,True);pieces.append((f.name,len(block),block[0][1],block[-1][1]))
    write_tsv(out/"parts.tsv",("file","rows","first_record","last_record"),pieces)
    write_tsv(out/"families.tsv",("family_id","published_or_assigned_name","source_record_memberships"),
              [(i,names[i],group_counts[i]) for i in sorted(names)])
    write_tsv(out/"designations.tsv",("group_id","group_name","chebi_records","nist_records"),
              [(k,v,counts["ChEBI",k],counts["NIST ASD",k]) for k,v in BUCKETS.items()])
    meta=dict(chebi_version=version,nonobsolete_chebi_terms_scanned=len(terms),chebi_records=sum(v for (s,k),v in counts.items() if s=="ChEBI"),
              nist_charged_records=len(seen),nist_neutral_rows_excluded=neutral,
              nist_atomic_numbers=sorted({z for z,_ in seen}),indexed_records=len(rows),named_families=len(names),
              chebi_sha256=digest(obo),nist_sha256=digest(nist),ancestry_assignments=0)
    (out/"snapshot.json").write_text(json.dumps(meta,indent=2)+"\n")
    # A single spreadsheet-readable download retains every source record and its named classifications.
    with zipfile.ZipFile(out/"ion-family-register.zip","w") as archive:
        txt=io.StringIO(newline="")
        writer=csv.writer(txt,delimiter="\t",lineterminator="\n")
        writer.writerow([*COLUMNS,"chemical_family_name","named_family_labels"])
        for row in rows:
            writer.writerow([*row,BUCKETS[row[3]]," | ".join(names[k] for k in row[6].split("|"))])
        for filename,content in [("ion-assignments.tsv",txt.getvalue().encode()),
                                 ("named-families.tsv",(out/"families.tsv").read_bytes()),
                                 ("designation-key.tsv",(out/"designations.tsv").read_bytes())]:
            entry=zipfile.ZipInfo(filename,(2026,12,8,0,0,0))
            entry.compress_type=zipfile.ZIP_DEFLATED
            archive.writestr(entry,content)
    files=sorted([out/"ion-family-register.zip"]+[out/x[0] for x in pieces]+[out/(n+ext) for n,ext in (("parts",".tsv"),("families",".tsv"),("designations",".tsv"),("snapshot",".json"))])
    (out/"SHA256SUMS").write_text("".join(f"{digest(f)}  {f.name}\n" for f in files))
    return meta


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("chebi_obo_gz",type=Path);parser.add_argument("nist_tsv",type=Path)
    parser.add_argument("--out",type=Path,default=ROOT/"results/ion_registry")
    args=parser.parse_args()
    print(json.dumps(build(args.chebi_obo_gz,args.nist_tsv,args.out),indent=2))
