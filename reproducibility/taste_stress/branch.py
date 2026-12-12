"""Read any one of the 100,000 phase cards. Omit the number to audit every branch."""
import csv
import gzip
import sys
from inputs import NAMES, ROOT, OUT, START
from questions import STRESS, ORIGINS

WHO=["People selecting one or more labels in the specified live task",
     "The same people twice on an identical recipe",
     "A normalized delivery model",
     "An oral proxy and a separate sensor model",
     "An observer retaining or substituting information",
     "A sampling team with selectively missing assays",
     "A mixture of two hypothetical response distributions",
     "A simulated observer assigned a counterbalanced template",
     "A new taster held out of all training counts for this recipe",
     "A decision maker using exact binomial gates"]
WHEN=["From first label click until STOP","Original presentation followed by the scheduled repeat",
      "Four command bins, with four later bins for residuals","Each bin before and after compression and filtering",
      "Immediate decision and hypothetical later judgment","Untouched, sham and active collection, then sample recovery",
      "Across the stated number of binary judgments","After complete versus interrupted blocks",
      "First exposure supplies features, repeat supplies the held-out label",
      "At the specified endpoint sample sizes"]
WHY=["Varying the definition of early can change a descriptor rate even on fixed records.",
     "An identical program gives a reference for reporting changes with time and repetition.",
     "Two opposite pairs can cancel filter memory if the assumed response matches.",
     "The time course after two stages cannot by itself locate every source of delay.",
     "The same final answer can combine a remembered signal with a later cue.",
     "Contact, removal and recovery can move reported rates separately.",
     "Matching a pooled probability leaves the dependence across trials undetermined.",
     "Complete schedules can be balanced even when the retained slots are not.",
     "Mapping two features to the sphere changes neighborhood distances at fixed bandwidth.",
     "A quiet difference test can coexist with a wide interval of plausible effects."]
GATE=["Both recipes have paired live records for the specified period rule.",
      "The repeat and original each have usable live responses.",
      "Both command streams yielded finite terminal states.",
      "Both stages have a defined first-bin value.",
      "The initial probability and retained value are in range.",
      "The untreated and sham probabilities are defined.",
      "The two type probabilities define a valid mixture.",
      "The mirror contrast is represented in both retained and complete templates.",
      "All test participants have both features and a held-out target.",
      "Both endpoints have defined count distributions and rejection sets."]
STOP=["Randomize profiles with controlled ingredients and record physical arrival.",
      "Repeat identical samples at independently randomized positions.",
      "Measure carry, late residual and line effects on a bench fixture.",
      "Calibrate the sensor separately using an independently known signal.",
      "Use separate response blocks with no late cue available at the early decision.",
      "Check sham contact and record every failed sample by reason.",
      "Collect independent repeat sessions before labeling a person or group.",
      "Audit the actual randomization, prior exposure and withdrawals.",
      "Freeze the distance rule and test it on a new panel.",
      "Justify margins and calibrate the analysis for the real unit of replication."]


def card(f,i,r,root):
    a,b,d,c,h,x,y,z=[float(r[k]) for k in ("A","B","difference","check3","check4","X","Y","Z")]
    status="observed report summary" if f<2 else "held-out reconstruction" if f==8 else "conditional model"
    prior=f'Phase {ORIGINS[f]} motivated this test. ' if i==0 else (
        f'Parent {root["phase"]} asked {root["question"]} Answer {root["left"]}={float(root["A"]):.6g}, '
        f'{root["right"]}={float(root["B"]):.6g}. ')
    verdict=("equal at display tolerance" if not d else
             r["left"]+" is "+("higher" if d>0 else "lower")+" than "+r["right"])
    path=("The next nine diagnostics are eligible. Start at "+str(1+int(r["phase"]))+"."
          if i==0 else "Stop at the stated comparison. No inference to mechanism.")
    return "\n".join([
        f'Phase {r["phase"]} · {status}',
        prior+GATE[f],
        "Who? "+WHO[f]+(" (paired n="+r["n_paired"]+")" if r["n_paired"] else "")+".",
        "What? "+r["question"],
        "Where? "+r["branch"]+" branch. Unit: "+r["unit"]+".",
        "Why? "+WHY[f],
        "When? "+WHEN[f]+".",
        f'How? {r["left"]} {a:.7g} versus {r["right"]} {b:.7g}. Spherical DNE ({x:.6g}, {y:.6g}, {z:.6g}), inverse and order checked.',
        f'If? A minus B under {STRESS[f]} gives {c:+.6g} and {h:+.6g}.',
        f'Can? For these inputs, {verdict} ({d:+.6g}). '+path,
        "Still needed. "+STOP[f]])


def main(number=None):
    checked=0
    for f,name in enumerate(NAMES):
        for part in (1,2):
            first=START+f*10000+5000*(part-1)
            if number is not None and not first<=number<first+5000:
                continue
            with gzip.open(ROOT/OUT/f"{name}_{part}.tsv.gz","rt") as stream:
                for j,r in enumerate(csv.DictReader(stream,delimiter="\t")):
                    i=j%10
                    if i==0:
                        root=r
                    assert r["parent"]==(str(ORIGINS[f]) if i==0 else root["phase"])
                    if number is not None and int(r["phase"])!=number:
                        continue
                    text=card(f,i,r,root)
                    assert all("\n"+w+"? " in text for w in "Who What Where Why When How If Can".split())
                    checked+=1
                    if number is not None:
                        print(text)
    assert checked==(100000 if number is None else 1)
    if number is None:
        print("All eight perspectives rendered for 100,000 questions.")


if __name__=="__main__":
    if len(sys.argv)>1 and not START<=int(sys.argv[1])<START+100000:
        sys.exit("Use a phase number between 105205 and 205204.")
    main(int(sys.argv[1]) if len(sys.argv)>1 else None)
