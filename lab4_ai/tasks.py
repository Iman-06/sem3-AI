# analyze_traces.py
import sys, re, statistics

def parse_last_rtt(filename):
    # Parses traceroute -n -q 3 output; returns average of RTTs to the last hop in ms
    last_hop_line = None
    with open(filename, 'r') as f:
        lines = f.readlines()
    # hop lines typically start with hop number and space
    hop_lines = [ln.strip() for ln in lines if re.match(r'^\s*\d+\s+', ln)]
    if not hop_lines:
        return None
    last_hop_line = hop_lines[-1]
    # find all RTTs in ms in that line
    rtts = re.findall(r'(\d+(?:\.\d+)?)\s*ms', last_hop_line)
    if not rtts:
        return None
    rtts = [float(x) for x in rtts]
    return sum(rtts)/len(rtts)

def main(files):
    samples = []
    for fn in files:
        val = parse_last_rtt(fn)
        if val is None:
            print(f"Warning: could not parse {fn}")
        else:
            samples.append(val)
    if not samples:
        print("No samples parsed.")
        return
    mean = statistics.mean(samples)
    stdev = statistics.stdev(samples) if len(samples)>1 else 0.0
    print(f"Parsed {len(samples)} runs")
    print(f"Mean RTT to destination = {mean:.3f} ms")
    print(f"Stddev RTT = {stdev:.3f} ms")
    print("Samples:", ", ".join(f"{x:.3f}" for x in samples))

if __name__ == "_main_":
    if len(sys.argv)<2:
        print("Usage: python analyze_traces.py trace_run1.txt trace_run2.txt ...")
    else:
        main(sys.argv[1:])

from math import comb
p = 0.1
n = 120
prob = sum(comb(n,k)*(p**k)*((1-p)**(n-k)) for k in range(51, n+1))
print(prob) 
