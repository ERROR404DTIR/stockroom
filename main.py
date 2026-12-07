#!/usr/bin/env python3
"""Calculate replenishment quantities against minimum stock and target levels."""
import argparse,csv,json,sys
from pathlib import Path
REQUIRED=["sku","on_hand","reorder_at","target"]
def run(rows):
    out=[]
        for r in rows:
            have=int(r['on_hand']); minimum=int(r['reorder_at']); target=int(r['target'])
            if min(have,minimum,target)<0 or target<minimum: raise ValueError('invalid stock thresholds')
            out.append({'sku':r['sku'],'reorder':max(0,target-have) if have<=minimum else 0})
        return {'items':out,'total_units':sum(x['reorder'] for x in out)}
def main():
 p=argparse.ArgumentParser(description="Calculate replenishment quantities against minimum stock and target levels."); p.add_argument("input",type=Path); p.add_argument("--output",type=Path); a=p.parse_args()
 try:
  with a.input.open(newline="",encoding="utf-8-sig") as f:
   reader=csv.DictReader(f); missing=set(REQUIRED)-set(reader.fieldnames or [])
   if missing: raise ValueError("missing columns: "+", ".join(sorted(missing)))
   result=run(list(reader))
  data=json.dumps(result,indent=2,ensure_ascii=False)
  if a.output: a.output.write_text(data+"\n",encoding="utf-8")
  else: print(data)
 except (OSError,ValueError,KeyError,TypeError) as e: print("error: "+str(e),file=sys.stderr); return 2
 return 0
if __name__=="__main__": raise SystemExit(main())
