"""Read-only DXF paper layout/viewport inventory; never changes DWG or proves plot."""
import argparse,json,math
from pathlib import Path
import ezdxf
from ezdxf.lldxf import const

def denominator(paper_height,model_height,model_mm_per_unit,paper_mm_per_unit):
    vals=(paper_height,model_height,model_mm_per_unit,paper_mm_per_unit)
    if any(isinstance(v,bool) or not isinstance(v,(int,float)) or not math.isfinite(v) or v<=0 for v in vals):raise ValueError("positive finite heights and explicit unit factors required")
    return (model_height*model_mm_per_unit)/(paper_height*paper_mm_per_unit)

def viewport_info(v,model_mm,paper_mm):
    w,h,mh=v.dxf.width,v.dxf.height,v.dxf.view_height
    flags=v.dxf.flags; center=v.dxf.view_center_point
    direction=v.dxf.view_direction_vector
    twist=v.dxf.view_twist_angle
    target=v.dxf.view_target_point
    warnings=[]
    if min(w,h,mh)<=0:warnings.append("invalid dimensions")
    clipped=bool(flags&const.VSF_NON_RECTANGULAR_CLIPPING) or bool(v.has_extended_clipping_path)
    perspective=bool(flags&const.VSF_PERSPECTIVE_MODE)
    # DCS centre equals WCS XY only for plan/no twist and zero target.
    simple=not clipped and not perspective and abs(twist)<1e-8 and abs(direction.x)<1e-8 and abs(direction.y)<1e-8 and direction.z>0 and target.magnitude<1e-8 and min(w,h,mh)>0
    bounds=None
    if simple:
        mw=mh*w/h
        bounds=[center.x-mw/2, center.y-mh/2,center.x+mw/2,center.y+mh/2]
    else:warnings.append("non-simple view; validate native view transform and clip")
    locked=bool(flags&const.VSF_LOCK_ZOOM)
    if not locked:warnings.append("viewport unlocked")
    if v.dxf.status<=0 or flags&const.VSF_TURN_VIEWPORT_OFF:warnings.append("inactive/off viewport")
    return {"id":v.dxf.id,"handle":v.dxf.handle,"layer":v.dxf.layer,"paper_center":list(v.dxf.center),"paper_width":w,"paper_height":h,"view_center_dcs":list(center),"model_view_height":mh,"scale_denominator":denominator(h,mh,model_mm,paper_mm) if min(w,h,mh)>0 else None,"paper_to_model_units_ratio":h/mh if mh>0 else None,"simple_model_xy_bounds":bounds,"twist":twist,"direction":list(direction),"view_target":list(target),"locked":locked,"clipped":clipped,"perspective":perspective,"frozen_layers":list(v.frozen_layers),"warnings":warnings}

def inspect_doc(doc,model_mm,paper_mm):
    result=[]
    for layout in doc.layouts:
        if layout.name=="Model":continue
        attrs=layout.dxf_layout.dxf
        row={"name":layout.name,"taborder":attrs.taborder,"plot_configuration":attrs.plot_configuration_file,"paper_size_name":attrs.paper_size,"paper_width":attrs.paper_width,"paper_height":attrs.paper_height,"plot_style":attrs.current_style_sheet,"paper_plot_scale": [attrs.scale_numerator,attrs.scale_denominator],"viewports":[]}
        for v in layout.query("VIEWPORT"):
            if v.dxf.id==1:continue
            row["viewports"].append(viewport_info(v,model_mm,paper_mm))
        result.append(row)
    return result

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("file",type=Path);p.add_argument("--model-mm-per-unit",type=float,required=True);p.add_argument("--paper-mm-per-unit",type=float,required=True);a=p.parse_args()
    denominator(1,1,a.model_mm_per_unit,a.paper_mm_per_unit)
    print(json.dumps(inspect_doc(ezdxf.readfile(a.file),a.model_mm_per_unit,a.paper_mm_per_unit),indent=2,allow_nan=False))
if __name__=="__main__":main()
