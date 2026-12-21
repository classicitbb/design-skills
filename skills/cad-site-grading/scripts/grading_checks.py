"""Deterministic metric grading checks from explicit, verified inputs; not survey/TIN creation."""
import argparse,json,math
from pathlib import Path

def number(v):
    if isinstance(v,bool) or not isinstance(v,(int,float)) or not math.isfinite(v): raise ValueError("finite numeric input required")
    return float(v)

def slope(a,b):
    if len(a)!=3 or len(b)!=3: raise ValueError("XYZ triples in mm required")
    a=tuple(map(number,a)); b=tuple(map(number,b))
    run=math.hypot(b[0]-a[0],b[1]-a[1])
    if run<=0: raise ValueError("zero horizontal run")
    rise=b[2]-a[2]
    return {"run_mm":run,"rise_mm":rise,"signed_grade_percent":100*rise/run,"downslope":"b_to_a" if rise>0 else "a_to_b" if rise<0 else "level"}

def cross_area(a,b,c):
    return abs((b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]))/2

def clip_sign(poly,sign):
    out=[]
    for a,b in zip(poly,poly[1:]+poly[:1]):
        inside=sign*a[2]>=0
        target=sign*b[2]>=0
        if inside:out.append(a)
        if inside!=target:
            t=a[2]/(a[2]-b[2])
            out.append((a[0]+t*(b[0]-a[0]),a[1]+t*(b[1]-a[1]),0.0))
    return out

def integral(poly):
    return sum(cross_area(poly[0],poly[i],poly[i+1])*(poly[0][2]+poly[i][2]+poly[i+1][2])/3 for i in range(1,len(poly)-1))

def triangle(xy,eg,fg):
    if len(xy)!=3 or len(eg)!=3 or len(fg)!=3 or any(len(p)!=2 for p in xy): raise ValueError("common 3-point XY triangle and 3 EG/FG elevations in mm required")
    p=[(number(v[0]),number(v[1]),number(f)-number(e)) for v,e,f in zip(xy,eg,fg)]
    area=cross_area(*p)
    if area<=0:raise ValueError("degenerate triangle")
    fill=max(0,integral(clip_sign(p,1)))/1e9
    cut=max(0,-integral(clip_sign(p,-1)))/1e9
    return {"area_m2":area/1e6,"fill_m3":fill,"cut_m3":cut,"net_fill_m3":fill-cut,"delta_mm":[x[2] for x in p]}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("input",type=Path);a=p.parse_args()
    rows=json.loads(a.input.read_text(encoding="utf-8"))
    result=[]
    for row in rows:
        if row["kind"]=="slope": r=slope(row["a_mm"],row["b_mm"])
        elif row["kind"]=="triangle": r=triangle(row["xy_mm"],row["eg_mm"],row["fg_mm"])
        else:raise ValueError("unknown kind")
        result.append({"id":row["id"],**r,"status":"calculated from supplied values; source and applicability not verified"})
    print(json.dumps(result,indent=2,allow_nan=False))
if __name__=="__main__":main()
