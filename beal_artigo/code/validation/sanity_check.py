
import math, random, json, csv, time
from pathlib import Path

try:
    import sympy as sp
except Exception:
    import subprocess, sys
    subprocess.check_call([sys.executable, "-m", "pip", "install", "-q", "sympy"])
    import sympy as sp

OUT = Path("out"); OUT.mkdir(exist_ok=True, parents=True)

def h(n: int) -> float:
    return math.log(max(1, abs(n)))

def rad(n: int) -> int:
    n = abs(n)
    if n <= 1:
        return 1
    fac = sp.factorint(n)
    r = 1
    for p in fac.keys():
        r *= p
    return r

def gen_coprime_triples(n_samples=1500, lo=10**3, hi=10**6, seed=12345):
    rng = random.Random(seed)
    triples = []
    for _ in range(n_samples * 4):
        mode_r = rng.random()
        if mode_r < 0.4:
            A = rng.randrange(int(0.5*hi), hi+1)
            B = rng.randrange(1, max(2, int(0.01*hi)))
            a = rng.choice([-1,1]) * A
            b = rng.choice([-1,1]) * B
        elif mode_r < 0.8:
            B = rng.randrange(int(0.5*hi), hi+1)
            A = rng.randrange(1, max(2, int(0.01*hi)))
            a = rng.choice([-1,1]) * A
            b = rng.choice([-1,1]) * B
        else:
            M = rng.randrange(max(lo, 10**3), hi+1)
            delta = max(1, int(0.02*M))
            a = rng.randrange(M-delta, M+delta+1) * rng.choice([-1,1])
            b = rng.randrange(M-delta, M+delta+1) * rng.choice([-1,1])

        c = a + b
        if c == 0:
            continue
        if sp.gcd(a, b) != 1:
            continue
        if max(abs(a),abs(b),abs(c)) < lo:
            continue
        if abs(a) >= 2*abs(b):
            reg = "unbalanced_a"
        elif abs(b) >= 2*abs(a):
            reg = "unbalanced_b"
        else:
            reg = "balanced"
        triples.append((a,b,c,reg))
        if len(triples) >= n_samples:
            break
    return triples

def analyze(triples):
    rows = []
    worst = {"global": None, "balanced": None, "unbalanced_a": None, "unbalanced_b": None}
    stats = {"global": [], "balanced": [], "unbalanced_a": [], "unbalanced_b": []}
    for (a,b,c,reg) in triples:
        H = h(a)+h(b)+h(c)
        R = math.log(rad(a*b*c))
        gap = H - R
        delta_loc = gap/H if H>0 else float("nan")
        row = {"a":a,"b":b,"c":c,"regime":reg,"H":H,"R":R,"gap":gap,"delta_loc":delta_loc}
        rows.append(row)
        if not math.isnan(delta_loc):
            stats["global"].append(delta_loc)
            stats[reg].append(delta_loc)
            if worst["global"] is None or delta_loc < worst["global"]["delta_loc"]:
                worst["global"] = row
            if worst[reg] is None or delta_loc < worst[reg]["delta_loc"]:
                worst[reg] = row

    def summarize(arr):
        if not arr:
            return {"count":0}
        arrs = sorted(arr)
        def pct(p):
            k = max(0, min(len(arrs)-1, int(p*(len(arrs)-1))))
            return float(arrs[k])
        return {
            "count": len(arrs),
            "min": float(arrs[0]),
            "p01": pct(0.01),
            "p05": pct(0.05),
            "p10": pct(0.10),
            "median": pct(0.50),
            "p90": pct(0.90),
            "mean": float(sum(arrs)/len(arrs))
        }

    summary = {
        "global": summarize(stats["global"]),
        "balanced": summarize(stats["balanced"]),
        "unbalanced_a": summarize(stats["unbalanced_a"]),
        "unbalanced_b": summarize(stats["unbalanced_b"]),
        "worst": worst
    }
    return rows, summary

def main():
    triples = gen_coprime_triples(n_samples=2000, lo=10**4, hi=10**7, seed=202311)
    t0 = time.time()
    rows, summary = analyze(triples)
    dt = time.time() - t0

    report = {
        "config": {"n_samples": len(triples), "lo": 10**4, "hi": 10**7, "seed": 202311},
        "summary": summary,
        "notes": "delta_loc = (H - R)/H. Teste empírico de sanidade, não substitui prova.",
        "runtime_sec": dt
    }
    Path("out/validation_report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    with Path("out/samples.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["a","b","c","regime","H","R","gap","delta_loc"])
        w.writeheader()
        for r in rows:
            w.writerow(r)
    print("[OK] out/validation_report.json e out/samples.csv gerados")

if __name__ == "__main__":
    main()
