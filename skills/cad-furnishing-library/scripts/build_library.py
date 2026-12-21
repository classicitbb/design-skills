"""Build original concept-only, millimetre DXF named blocks from a local catalog.

Requires ezdxf. No downloads or external services. Output must not exist.
Gallery is a separate sample modelspace; import named block definitions only.
"""
import argparse
import json
import math
from pathlib import Path
import ezdxf
from ezdxf import bbox

BASE = Path(__file__).resolve().parents[1]

def rect(b,x1,y1,x2,y2):
    b.add_lwpolyline([(x1,y1),(x2,y1),(x2,y2),(x1,y2)],close=True)

def line(b,x1,y1,x2,y2):
    if (x1,y1)!=(x2,y2): b.add_line((x1,y1),(x2,y2))

def circle(b,x,y,r):
    b.add_circle((x,y),r)

def plan(b,a):
    w,d,k=a["width_mm"],a["depth_mm"],a["kind"]
    l,r=-w/2,w/2
    if k in ("tree","palm","shrub","symbol_circle","round"):
        cy=0 if k!="round" else d/2
        b.add_ellipse((0,cy),major_axis=(w/2,0),ratio=d/w) if w>=d else b.add_ellipse((0,cy),major_axis=(0,d/2),ratio=w/d)
        if k in ("tree","palm","shrub"):
            circle(b,0,cy,min(w,d)*.04)
            n=8 if k=="palm" else 10
            for i in range(n):
                t=2*math.pi*i/n
                if k=="palm":
                    line(b,0,cy,.44*w*math.cos(t),cy+.44*d*math.sin(t))
                    for off in (-.22,.22):
                        line(b,.22*w*math.cos(t+off),cy+.22*d*math.sin(t+off),.40*w*math.cos(t),cy+.40*d*math.sin(t))
                elif k=="tree":
                    line(b,.13*w*math.cos(t),cy+.13*d*math.sin(t),.39*w*math.cos(t),cy+.39*d*math.sin(t))
                else:
                    circle(b,.22*w*math.cos(t),cy+.22*d*math.sin(t),.08*min(w,d))
        elif k=="symbol_circle":
            line(b,-.30*w,0,.30*w,0);line(b,0,-.30*d,0,.30*d)
        return
    rect(b,l,0,r,d)
    m=min(w,d)*.075
    if k=="bed":
        rect(b,l+m,m,r-m,d-m)
        line(b,l+m,d*.29,r-m,d*.29)
        n=1 if w<1250 else 2
        for i in range(n):
            x=l+2*m+i*(w-4*m)/n
            rect(b,x,2*m,x+(w-4*m)/n-m,d*.22)
    elif k=="sofa":
        rect(b,l+m,m,r-m,d*.20)
        line(b,l+2*m,d*.2,l+2*m,d*.94);line(b,r-2*m,d*.2,r-2*m,d*.94)
        n=max(1,round(w/750))
        for i in range(n):
            x=l+2*m+i*(w-4*m)/n
            rect(b,x+.1*m,d*.28,x+(w-4*m)/n-.1*m,d*.90)
    elif k=="chair":
        rect(b,l+m,d*.16,r-m,d-m);line(b,l, d*.17,r,d*.17)
    elif k in ("cabinet","wardrobe","fridge","appliance","laundry"):
        line(b,l+m,d*.90,r-m,d*.90)
        if k in ("wardrobe","fridge") or (k=="cabinet" and w>=900):
            line(b,0,m,0,d*.9);line(b,-w*.07,d*.83,-w*.07,d*.87);line(b,w*.07,d*.83,w*.07,d*.87)
        else:
            line(b,-w*.22,d*.85,w*.22,d*.85)
        if k=="laundry":circle(b,0,d*.50,min(w,d)*.24)
    elif k in ("sink","bath"):
        rect(b,l+m,m,r-m,d-m)
        if k=="sink" and "_2" in a["id"]:line(b,0,m,0,d-m)
        circle(b,0 if k!="bath" else (l+.18*w),d*.55,min(w,d)*.04)
    elif k=="wc":
        rect(b,l+m,m,r-m,d*.24)
        b.add_ellipse((0,d*.56),major_axis=(0,d*.33),ratio=min(.9,w*.37/(d*.33)))
        circle(b,0,d*.65,min(w,d)*.09)
    elif k=="cooktop":
        for x in (-w*.24,w*.24):
            for y in (d*.28,d*.71):circle(b,x,y,min(w,d)*.15)
    elif k=="shower":
        rect(b,l+m,m,r-m,d-m);circle(b,0,d*.50,min(w,d)*.045)
        for x,y in ((l+m,m),(r-m,m),(l+m,d-m),(r-m,d-m)):line(b,x,y,0,d*.50)
    elif k=="table":
        for x in (l+m,r-m*2):
            for y in (m,d-m*2):rect(b,x,y,x+m,y+m)
    elif k=="planter":
        rect(b,l+m,m,r-m,d-m)
        for i in range(3):circle(b,l+w*(i+1)/4,d/2,min(w,d)*.10)
    elif k=="grate":
        for i in range(1,8):line(b,l+w*i/8,m,l+w*i/8,d-m)
    elif k in ("gate","symbol_rect"):
        line(b,l,0,r,d);line(b,l,d,r,0)

def front(b,a,side=False):
    w=a["depth_mm"] if side else a["width_mm"]
    h=a["height_mm"]
    k=a["kind"]
    l=0 if side else -w/2
    r=l+w
    rect(b,l,0,r,h)
    if k=="bed":
        line(b,l,h*.30,r,h*.30);line(b,l,h*.50,r,h*.50)
    elif k in ("sofa","chair"):
        line(b,l,h*.48,r,h*.48)
    elif k in ("table","round","cabinet","wardrobe","fridge","appliance","laundry"):
        line(b,l,h*.08,r,h*.08)
        if k in ("table","round"):line(b,l,h*.94,r,h*.94)
        elif k in ("cabinet","wardrobe","fridge") and not side:
            line(b,l+w*.5,h*.08,l+w*.5,h)
        elif k=="laundry" and not side:circle(b,l+w*.5,h*.52,min(w,h)*.30)
    elif k in ("sink","bath"):
        line(b,l,h*.9,r,h*.9)
    elif k=="wc":
        line(b,l,h*.55,r,h*.55)
    elif k=="shower":
        line(b,l,h*.06,r,h*.06);line(b,l+w*.5,h*.06,l+w*.5,h)

def build(catalog,output,only=None):
    rows=catalog["assets"]
    if only: rows=[a for a in rows if a["id"]==only]
    if not rows: raise ValueError("asset id not found")
    if output.exists(): raise FileExistsError(str(output))
    output.parent.mkdir(parents=True,exist_ok=True)
    doc=ezdxf.new("R2013")
    doc.units=4
    doc.header["$MEASUREMENT"]=1
    for layer,color in (("FURN-PLAN",7),("FURN-ELEV",7),("LAND-PLAN",3),("LIB-TEXT",8)):
        doc.layers.new(layer,dxfattribs={"color":color})
    m=doc.modelspace()
    # Rows sized uniformly according to largest extent; maintain 1:1 samples.
    span=max(max(a["width_mm"],a["depth_mm"],a["height_mm"] or 0) for a in rows)
    spacing=span*2.1
    for i,a in enumerate(rows):
        assert all(a[q]>0 for q in ("width_mm","depth_mm"))
        xx=(i%5)*spacing; yy=-(i//5)*spacing
        for view in a["views"]:
            name=a["id"]+"_"+view
            b=doc.blocks.new(name)
            b.block_record.dxf.units=4
            if view=="P":plan(b,a)
            else:front(b,a,side=view=="S")
            if view=="P":
                m.add_blockref(name,(xx,yy),dxfattribs={"layer":"FURN-PLAN" if catalog["domain"]=="furnishing" else "LAND-PLAN"})
            # Elevation definitions are deliberately not drawn in gallery to
            # avoid accidentally importing repeated symbols as furniture.
        m.add_text(a["id"],dxfattribs={"height":max(65,span*.025),"insert":(xx-a["width_mm"]/2,yy-max(a["depth_mm"]*.65,span*.09)),"layer":"LIB-TEXT"})
    if doc.audit().errors:raise ValueError("DXF pre-write audit failed")
    doc.saveas(output)
    # Read-back proof: block definitions, exact physical extents, insertion units.
    reopened=ezdxf.readfile(output)
    if reopened.units!=4 or reopened.audit().errors:raise ValueError("DXF invalid or wrong units")
    for a in rows:
        for view in a["views"]:
            b=reopened.blocks[a["id"]+"_"+view]
            ext=bbox.extents(b)
            want=(a["width_mm"],a["depth_mm"]) if view=="P" else ((a["width_mm"] if view=="F" else a["depth_mm"]),a["height_mm"])
            if not ext.has_data or abs(ext.size.x-want[0])>.1 or abs(ext.size.y-want[1])>.1:raise ValueError(f"extent mismatch {a['id']}:{view} {ext.size} vs {want}")
            if b.block_record.dxf.units!=4:raise ValueError("block units invalid")
    print(f"{len(rows)} objects; {sum(len(a['views']) for a in rows)} definitions; read-back PASS: {output}")

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--catalog",type=Path,default=BASE/"assets"/"catalog.json")
    p.add_argument("--output",type=Path,required=True)
    p.add_argument("--asset",help="optional exact asset ID")
    args=p.parse_args()
    build(json.loads(args.catalog.read_text(encoding="utf-8")),args.output,args.asset)

if __name__=="__main__":
    main()
