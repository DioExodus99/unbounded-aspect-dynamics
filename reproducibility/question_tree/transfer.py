"""Four-check series for the independent sodium/potassium hydration follow-up."""
from fractions import Fraction
import numpy as np
from evaluate import counts,forecasts,result,two_losses
from plan import read


def difference(y,g,label):
    n,h=counts(y,g)
    floor=min(n[:2])
    val=Fraction(int(h[1]),int(n[1]))-Fraction(int(h[0]),int(n[0])) if floor>=5 else None
    return result(val,floor,f"{label}. Other {h[0]}/{n[0]}, high occupancy {h[1]}/{n[1]}.")


def transfer_tree(path):
    records=read(path)
    data={}
    for species in ("Na","K"):
        selected=[r for r in records if r["species"]==species]
        data[species]={k:np.array([int(r[k]) for r in selected]) for k in selected[0] if k!="species"}
    na=data["Na"]
    y=(na["replacement"]>0).astype(int)
    gate=((na["old_cone"]>=2)&(na["new_cone"]>=2)).astype(int)
    late=na["pair"]>=32
    ids=np.unique(na["ion"][late])
    matched=[]
    deleted=[]
    for ion in ids:
        keep=late&(na["ion"]==ion)
        n,h=counts(y[keep],gate[keep])
        w=int(min(n[:2]))
        if w>=3:
            v=Fraction(int(h[1]),int(n[1]))-Fraction(int(h[0]),int(n[0]))
            matched.append((w,v,int(sum(n))))
        other=late&(na["ion"]!=ion)
        deleted.append(difference(y[other],gate[other],"Leave one sodium out"))
    covered=sum(s for _,_,s in matched)
    floor=min(z.support for z in deleted)
    adj=result(sum(w*v for w,v,_ in matched)/sum(w for w,_,_ in matched) if matched and covered*2>=late.sum() else None,
               covered,f"Matched {covered}/{late.sum()} later cases within {len(matched)} sodium ions.")
    omit=result(min(z.value for z in deleted) if floor>=5 else None,floor,
                f"Lowest remaining rate difference across {len(deleted)} single-ion omissions.")
    root=[difference(y[~late],gate[~late],"Early"),difference(y[late],gate[late],"Late"),adj,omit]
    out=[(root,"Transfer high occupancy from the original salt-water trajectory to independently generated sodium coordinates.",None,None,"transfer")]
    denominator=na["old_shell"]*na["new_shell"]
    expect=np.divide(na["shared_shell"]*na["old_cone"]*na["new_cone"],denominator,
                     out=np.zeros(len(y)),where=denominator!=0)
    excess=na["shared_cone"]-expect
    def avg(mask,tag):
        n=int(mask.sum())
        detail=f"{tag}. N={n}"
        if n:
            detail+=f", observed mean {na['shared_cone'][mask].mean():.7g}, mixing mean {expect[mask].mean():.7g}"
        return result(excess[mask].mean() if n>=5 else None,n,detail+".")
    leaves=[]
    for side in (1,0):
        inc=gate==side
        subset=inc&late
        means=[]
        cover=0
        for ion in ids:
            sel=subset&(na["ion"]==ion)
            if sel.sum()>=5:
                cover+=int(sel.sum())
                means.append(excess[sel].mean())
        balanced=result(np.mean(means) if means and 2*cover>=subset.sum() else None,cover,
                        f"{cover}/{subset.sum()} later cases, {len(means)} ions weighted equally.")
        parts=[avg(inc&(na["pair"]//8==k),f"Block {k}") for k in range(4,8)]
        minimum=min(v.support for v in parts)
        worst=result(min(v.value for v in parts) if minimum>=5 else None,minimum,
                     "Four late-block excesses "+", ".join(f"{v.value:.7g}" if v.value is not None else "unscored" for v in parts)+".")
        out.append(([avg(inc&~late,"Early"),avg(subset,"Late"),balanced,worst],
                   f"Condition on high occupancy {'present' if side else 'absent'} and hold the full-shell overlap fixed.",None,None,"identity"))
        k=data["K"]
        mask=((k["old_cone"]>=2)&(k["new_cone"]>=2))==side
        sy=y[inc]
        dy=(k["replacement"][mask]>0).astype(int)
        source=(na["old_shell"][inc]>=6).astype(int)
        dest=(k["old_shell"][mask]>=6).astype(int)
        p,s=forecasts(sy,source,dest)
        freq=(sum(sy)+.5)/(len(sy)+1)
        checks=two_losses(dy,np.full(len(dy),freq),p,s,freq)
        leaves.append((checks,f"Fit {len(sy)} sodium cases; score {len(dy)} potassium cases with the same occupancy branch.",None,None,"cross_species"))
    return out+leaves
