"""Read-only DXF hatch inventory. Unsupported curves and ambiguity are HOLD, not proof."""
import argparse,json,math
from pathlib import Path
import ezdxf
from ezdxf.entities.boundary_paths import PolylinePath

def orient(a,b,c):
    return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
def segment_hits(a,b,c,d):
    eps=1e-9
    def within(p,q,r):
        return min(p[0],q[0])-eps<=r[0]<=max(p[0],q[0])+eps and min(p[1],q[1])-eps<=r[1]<=max(p[1],q[1])+eps
    o1,o2,o3,o4=orient(a,b,c),orient(a,b,d),orient(c,d,a),orient(c,d,b)
    if ((o1>eps and o2<-eps) or(o2>eps and o1<-eps)) and ((o3>eps and o4<-eps) or(o4>eps and o3<-eps)):return True
    return any(abs(o)<=eps and within(p,q,r) for o,p,q,r in ((o1,a,b,c),(o2,a,b,d),(o3,c,d,a),(o4,c,d,b)))
def polygon(points):
    p=[tuple(v[:2]) for v in points]
    if len(p)>1 and p[0]==p[-1]:p.pop()
    n=len(p)
    if n<3 or len(set(p))!=n or any(not math.isfinite(c) for v in p for c in v): return "degenerate or repeated points"
    for i in range(n):
        for j in range(i+1,n):
            if j==i+1 or (i==0 and j==n-1):continue
            if segment_hits(p[i],p[(i+1)%n],p[j],p[(j+1)%n]):return "self-intersection"
    area=abs(sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(p,p[1:]+p[:1])))/2
    return "zero area" if area<=1e-9 else None

def inspect_doc(doc):
    results=[]
    # Include block definitions as well as layouts, once per entity handle.
    for h in doc.entitydb.values():
        if not h.is_alive or h.dxftype()!="HATCH":continue
        warnings=[]; paths=[]
        for i,path in enumerate(h.paths):
            row={"index":i,"flags":path.path_type_flags,"type":type(path).__name__,"source_handles":list(path.source_boundary_objects)}
            for handle in row["source_handles"]:
                obj=doc.entitydb.get(handle)
                if obj is None or not obj.is_alive:warnings.append(f"path {i}: missing source {handle}")
                elif obj.dxf.owner!=h.dxf.owner:warnings.append(f"path {i}: different owner {handle}")
            if h.dxf.associative and not row["source_handles"]:warnings.append(f"path {i}: association flag but no source handles")
            if isinstance(path,PolylinePath):
                row["closed"]=bool(path.is_closed);row["vertices"]=len(path.vertices)
                if not path.is_closed:warnings.append(f"path {i}: open")
                if any(v[2] for v in path.vertices):warnings.append(f"path {i}: curved bulges, native geometry verification required")
                elif len(path.vertices)>1000:warnings.append(f"path {i}: >1000 vertices, geometry check omitted")
                else:
                    msg=polygon(path.vertices)
                    if msg:warnings.append(f"path {i}: {msg}")
            else:warnings.append(f"path {i}: edge path requires curve-native verification")
            paths.append(row)
        if not paths:warnings.append("no loop")
        if not h.dxf.solid_fill and h.dxf.pattern_scale<=0:warnings.append("nonpositive pattern scale")
        if len(paths)>1:warnings.append("multiple loops: verify containment, islands and plot")
        results.append({"handle":h.dxf.handle,"owner":h.dxf.owner,"layer":h.dxf.layer,"pattern":h.dxf.pattern_name,"pattern_scale":h.dxf.pattern_scale,"hatch_style":h.dxf.hatch_style,"angle":h.dxf.pattern_angle,"solid":bool(h.dxf.solid_fill),"associative_flag":bool(h.dxf.associative),"paths":paths,"status":"HOLD" if warnings else "inventory checks clear; native association and plot not verified","warnings":warnings})
    return results
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("file",type=Path);a=p.parse_args()
    doc=ezdxf.readfile(a.file)
    print(json.dumps(inspect_doc(doc),indent=2))
if __name__=="__main__":main()
