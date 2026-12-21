"""Validate explicitly supplied measured clearance data, never determine code applicability."""
import argparse
import json
import math
import sys
from pathlib import Path

def check(rows):
    if not isinstance(rows, list):
        raise ValueError("expected a list of checks")
    result = []
    ids = set()
    for row in rows:
        if not isinstance(row, dict):
            raise ValueError("each check must be an object")
        cid = row.get("id")
        if not isinstance(cid, str) or not cid.strip() or cid in ids:
            raise ValueError("each check requires a unique nonempty id")
        ids.add(cid)
        measured = row.get("measured_mm")
        target = row.get("minimum_mm")
        for key, v in (("measured_mm", measured), ("minimum_mm", target)):
            if v is not None and (isinstance(v,bool) or not isinstance(v,(int,float)) or not math.isfinite(v) or v < 0):
                raise ValueError(f"{cid}: invalid {key}")
        basis = row.get("basis", "")
        verified = row.get("measurement_verified") is True
        applicable = row.get("criterion_applicable") is True
        if row.get("not_applicable") is True:
            if not isinstance(row.get("reason"),str) or not row["reason"].strip():
                raise ValueError(f"{cid}: N/A requires reason")
            status = "N/A"
        elif measured is None or target is None or not isinstance(basis,str) or not basis.strip() or not verified or not applicable:
            status = "HOLD"
        elif measured >= target:
            status = "PASS"
        else:
            status = "FAIL"
        result.append({**row, "status": status, "difference_mm": measured-target if measured is not None and target is not None else None})
    return result

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("input",type=Path)
    p.add_argument("--output",type=Path)
    ns=p.parse_args()
    try:
        result=check(json.loads(ns.input.read_text(encoding="utf-8")))
    except (OSError,ValueError) as e:
        p.error(str(e))
    output=json.dumps(result,indent=2,allow_nan=False)+"\n"
    if ns.output:
        ns.output.write_text(output,encoding="utf-8")
    else:
        sys.stdout.write(output)
    return 1 if any(r["status"] in ("FAIL","HOLD") for r in result) else 0

if __name__=="__main__":
    raise SystemExit(main())
