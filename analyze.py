import sys, csv
from collections import defaultdict

if len(sys.argv) < 2:
    print("Usage: python analyze.py execution.txt")
    raise SystemExit

path = sys.argv[1]
totals = defaultdict(int)
last_end = 0

def cat(desc):
    d = desc.lower()
    if d.startswith("cpu burst"): return "cpu"
    if d == "iret" or "switch to kernel" in d or "save context" in d or "find vector" in d or "obtain isr" in d:
        return "intr_overhead"
    if d.startswith("isr activity"): return "isr_body"
    return "other"

with open(path, newline="") as f:
    for start, dur, desc in csv.reader(f):
        start = int(start.strip()); dur = int(dur.strip()); desc = desc.strip()
        totals[cat(desc)] += dur
        if start + dur > last_end: last_end = start + dur

total = last_end
cpu = totals["cpu"]; intr = totals["intr_overhead"]; isr = totals["isr_body"]; other = totals["other"]

pct = lambda x: f"{(100.0*x/total):.1f}%" if total else "0.0%"
print(f"Total runtime: {total} ms")
print(f"  CPU work:           {cpu:6d} ms  ({pct(cpu)})")
print(f"  ISR body:           {isr:6d} ms  ({pct(isr)})")
print(f"  Interrupt overhead: {intr:6d} ms  ({pct(intr)})")
if other: print(f"  Other:              {other:6d} ms  ({pct(other)})")
