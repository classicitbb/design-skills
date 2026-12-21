"""Create an isolated synthetic 2-sheet grading / material example. No live drawing touched."""
import argparse
from pathlib import Path
import ezdxf
from ezdxf.lldxf import const

def box(space,points,layer):
    return space.add_lwpolyline(points,close=True,dxfattribs={"layer":layer})
def text(space,s,p,height,layer="NOTE"):
    return space.add_text(s,dxfattribs={"insert":p,"height":height,"layer":layer})
def build(output):
    if output.exists():raise FileExistsError(output)
    output.parent.mkdir(exist_ok=True,parents=True)
    doc=ezdxf.new("R2013");doc.units=4;doc.header["$MEASUREMENT"]=1
    for n,c,lw in (("SITE",7,35),("EG",8,13),("FG",4,25),("SPOT",7,18),("GRADE",4,18),("MAT-EDGE",7,18),("MAT-HATCH",8,9),("NOTE",7,18),("SHEET",7,25),("VIEWPORTS",8,9)):
        if n not in doc.layers:doc.layers.new(n,dxfattribs={"color":c,"lineweight":lw})
    doc.layers.get("VIEWPORTS").dxf.plot=0
    # Simple explicit planes: zEG=100025+.02*y and zFG=100100+.01*y mm.
    m=doc.modelspace()
    box(m,[(0,0),(30000,0),(30000,18000),(0,18000)],"SITE")
    for j,y in enumerate(range(1250,18000,2500)):
        # Dashed existing contours via separate synthetic line segments.
        for x in range(0,30000,1000):m.add_line((x,y),(min(x+650,30000),y),dxfattribs={"layer":"EG"})
        text(m,f"EG {100.025+.02*y/1000:.2f}",(350,y+150),200,"EG")
    for y in (5000,10000,15000):
        m.add_line((0,y),(30000,y),dxfattribs={"layer":"FG"});text(m,f"FG {100.1+.01*y/1000:.2f}",(23600,y+180),230,"FG")
    for x,y in ((4000,2300),(25000,16350),(15000,8000)):
        m.add_circle((x,y),90,dxfattribs={"layer":"SPOT"})
        m.add_line((x-180,y),(x+180,y),dxfattribs={"layer":"SPOT"});m.add_line((x,y-180),(x,y+180),dxfattribs={"layer":"SPOT"})
        text(m,f"EG {100.025+.02*y/1000:.3f} / FG {100.1+.01*y/1000:.3f}",(x-1900,y+400),230,"SPOT")
    for x,y in ((6000,12800),(13000,1800),(21000,11000)):
        m.add_line((x,y+1500),(x,y),dxfattribs={"layer":"GRADE"})
        m.add_line((x,y),(x-220,y+350),dxfattribs={"layer":"GRADE"});m.add_line((x,y),(x+220,y+350),dxfattribs={"layer":"GRADE"})
        text(m,"1.0% FG",(x+300,y+500),240,"GRADE")
    # Closed physical boundaries with hole, native hatch reference handles.
    outer=[(4000,3000),(12000,3000),(12000,12000),(4000,12000)]
    island=[(6000,5000),(10000,5000),(10000,10000),(6000,10000)]
    b1=box(m,outer,"MAT-EDGE");b2=box(m,island,"MAT-EDGE")
    hatch=m.add_hatch(dxfattribs={"layer":"MAT-HATCH"})
    hatch.set_pattern_fill("ANSI31",color=8,scale=40,style=0)
    hatch.associate(hatch.paths.add_polyline_path(outer,is_closed=True,flags=1),[b1])
    hatch.associate(hatch.paths.add_polyline_path(island,is_closed=True,flags=16),[b2])
    text(m,"PAVING (generic)",(4300,3500),220,"MAT-EDGE")
    text(m,"PLANTING ISLAND",(6200,7600),210,"MAT-EDGE")
    # Two 1:100 plan viewports; actual plot device calibration is separate.
    for name,num,title,freeze,notes in (
        ("C101 - Grading","C101","SITE GRADING",["MAT-HATCH","MAT-EDGE"],["EG dashed / FG continuous; levels in metres; synthetic local datum.","EG intervals 0.05 m; FG intervals 0.05 m; slope arrows to lower grade.","ILLUSTRATIVE: no survey or approval; no drainage outlet design."]),
        ("C102 - Materials","C102","MATERIAL HATCH",["EG","FG","SPOT","GRADE"],["Diagonal hatch = conceptual paving; internal unhatched region = planting.","Native boundary references included; hatch behavior to be verified in CAD.","ILLUSTRATIVE: no construction material or approval specification."])):
        layout=doc.layouts.new(name)
        layout.page_setup(size=(420,297),margins=(0,0,0,0),units="mm",scale=(1,1),name="A3 demonstration")
        box(layout,[(8,8),(402,8),(402,251),(8,251)],"SHEET")
        layout.add_line((8,47),(402,47),dxfattribs={"layer":"SHEET"})
        text(layout,title,(15,245),4.5)
        text(layout,"1:100 at A3 | model and paper mm",(15,239),2.7)
        vp=layout.add_viewport(center=(210,145),size=(340,185),view_center_point=(15000,9000),view_height=18500,dxfattribs={"layer":"VIEWPORTS"})
        vp.dxf.flags=const.VSF_LOCK_ZOOM
        vp.frozen_layers=freeze
        for i,note in enumerate(notes):text(layout,note,(15,38-i*6),2.7)
        text(layout,"SYNTHETIC REVIEW",(265,18),3.2)
        text(layout,num,(375,17),5)
        # Verified 5m horizontal scale bar = 50mm paper at 1:100.
        layout.add_line((335,242),(385,242),dxfattribs={"layer":"SHEET"})
        for x in (335,385):layout.add_line((x,240),(x,244),dxfattribs={"layer":"SHEET"})
        text(layout,"0",(333,245),2.2);text(layout,"5 m",(380,245),2.2)
        # North arrow is a symbolic synthetic +Y direction, not site survey.
        layout.add_line((392,218),(392,233),dxfattribs={"layer":"SHEET"})
        layout.add_line((392,233),(389,227),dxfattribs={"layer":"SHEET"});layout.add_line((392,233),(395,227),dxfattribs={"layer":"SHEET"});text(layout,"N",(390,236),3)
    # Default Layout1 blank: remove only in newly generated synthetic CAD.
    if "Layout1" in doc.layouts:doc.layouts.delete("Layout1")
    if doc.audit().errors:raise ValueError("prewrite audit failed")
    doc.saveas(output)
    reopened=ezdxf.readfile(output)
    if reopened.audit().errors:raise ValueError("read-back audit failed")
    print(f"Synthetic DXF saved: {output}")
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--output",type=Path,required=True);args=p.parse_args();build(args.output)
if __name__=="__main__":main()
