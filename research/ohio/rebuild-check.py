#!/usr/bin/env python3
"""Rebuild Ohio FY 2027 foundation funding (payment of December 18, 2026) from the statute.
Inputs: source-text/pay-*.csv. Run: python3 -I rebuild-check.py
Statute: R.C. 3317.011, .017, .0212, .0213, .0217, .019, .022, .051; H.B. 96 Sections 265.215 to 265.239."""
import csv, os, statistics

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "source-text")
SIX = ["Steubenville City", "Olentangy Local", "Vinton County Local", "Lancaster City",
       "Columbus City", "Cleveland Municipal"]


def num(v):
    try:
        return float(v.replace(",", ""))
    except ValueError:
        return v


def load(name):
    with open(os.path.join(D, f"pay-{name}.csv"), newline="", encoding="utf-8-sig") as f:
        r = csv.reader(f)
        head = [h.split("]")[0].lstrip("[") if h.startswith("[") else h for h in next(r)]
        return {row[0]: {h: num(v) for h, v in zip(head, row)} for row in r}


T = {n: load(n) for n in ["Base_Cost", "Local_Capacity", "Targeted_Assistance", "Detailed_SFPR",
                          "Summary_SFPR", "Transportation", "PS_Special_Ed", "Other_Adjustments"]}
IRNS = list(T["Detailed_SFPR"])
NAME = {i: T["Detailed_SFPR"][i]["District Name"] for i in IRNS}

# statewide amounts, R.C. 3317.018 (held at the FY 2024 amounts)
SABC, SACTE = 8241.61, 9855.62
SPED = [0.2435, 0.6179, 1.4845, 1.9812, 2.6830, 3.9554]        # 3317.013
EL = [0.2104, 0.1577, 0.1053]                                  # 3317.016
CTE = [0.6230, 0.5905, 0.2154, 0.1830, 0.1570]                 # 3317.014


def base_cost(b, counselor_guidance=None):
    ins = b["s4"]
    adm = b["b"]
    tsal = b["s5d"]
    r = lambda x: round(x + 1e-9, 2)  # the department rounds staff counts (and the average teacher cost) to two decimals
    person = lambda s: s * 1.16 + ins
    atc = r(person(tsal))
    teachers = r(b["b4"] / 20 + b["b5"] / 23 + b["b6"] / 25 + b["b7"] / 27 + b["b8"] / 18)
    special = max(r(adm / 150), 6)
    A = atc * teachers + atc * special + (teachers + special) * 90 * 1.16 * 5 + (teachers + special) * (tsal * 1.16 / 180) * 4
    g = counselor_guidance or b["s5e"]
    B = (max(r(b["b9"] / 360), 1) * person(g) + r(adm / 1000) * person(b["s5f"]) + max(r(adm / 250), 5) * person(b["s5e"])
         + adm * (b["s6a"] + b["s6c"] + b["s6d"] + 37.50))

    def officer(hi, lo):
        if adm > 4000:
            return hi * 1.16 + ins
        if adm < 500:
            return lo * 1.16 + ins
        return (adm - 500) * ((hi * 1.16 - lo * 1.16) / 3500) + lo * 1.16 + ins

    sup = officer(160000, 80000)
    admins = max(r(adm / 750), 2)
    other = ((sup - ins) * (b["s5b"] / b["s5a"]) + ins) * admins
    C = (sup + officer(130000, 60000) + other + min(max(r(adm / 850), 2), 35) * person(b["s5h"])
         + max(r(adm / 5000), 1) * person(b["s5g"]) + max(r((admins + 1) / 3), 1) * person(b["s5i"]) + 31 * adm)
    n, q = b["a"], r(adm / 400)
    lead = ((sup - ins) * (b["s5c"] / b["s5a"]) + ins) * r(adm / 450)
    support = (n if q < n else min(n * 3, q)) * person(b["s5j"])
    Dd = lead + support + adm * (b["s6g"] - b["s6c"])
    E = adm * b["s6b"] if b["E1"] == "Yes" else 0
    F = A + B + C + Dd + E
    return {"A": A, "B": B, "C": C, "D": Dd, "E": E, "F": F, "G": F / adm}


# Middle Bass and North Bass (islands) report zero enrolled ADM: excluded from medians, rebuild and counts.
EXCLUDED = [i for i in IRNS if T["Detailed_SFPR"][i]["a"] <= 0]
ALL_IRNS, IRNS = IRNS, [i for i in IRNS if i not in EXCLUDED]

# ---- statewide values computed from the district rows ----
LC = T["Local_Capacity"]
med_income = statistics.median(LC[i]["I5"] for i in IRNS)
ratios = sorted((LC[i]["I5"] / med_income for i in IRNS), reverse=True)
r40 = ratios[39]
ww = {}
for i in IRNS:
    l = LC[i]
    v = min((l["V2"] + l["V3"] + l["V4"]) / 3, l["V2"])
    inc = min((l["I2"] + l["I3"] + l["I4"]) / 3, l["I2"])
    ww[i] = 0.6 * round(v) + 0.4 * round(inc)
# the department divides by this count rounded to two decimals (found by matching column D)
ta_adm = {i: round(T["Detailed_SFPR"][i]["a"] - T["Targeted_Assistance"][i]["a1"] + T["Targeted_Assistance"][i]["a2"], 2) for i in IRNS}
med_ww = statistics.median(ww.values())
med_wwpp = statistics.median(ww[i] / ta_adm[i] for i in IRNS)


def rebuild(i):
    b, l, d, tr, ps = (T[k][i] for k in ["Base_Cost", "Local_Capacity", "Detailed_SFPR", "Transportation", "PS_Special_Ed"])
    o = {}
    bc = base_cost(b)
    o["agg_base_cost"] = bc["F"]
    bcpp = o["bcpp"] = round(bc["G"], 2)
    # local capacity, 3317.017(A)
    A1 = l["A1"]
    val = min((l["V2"] + l["V3"] + l["V4"]) / 3, l["V2"]) / A1
    inc = min((l["I2"] + l["I3"] + l["I4"]) / 3, l["I2"]) / A1
    mi = l["I5"] * l["I6"] / A1
    ratio = l["I5"] / med_income
    pct = 0.025 if ratio >= r40 else ((ratio - 1) * 0.0025 / (r40 - 1) + 0.0225 if ratio > 1 else ratio * 0.0225)
    pct = round(pct, 8)  # the report carries the percentage at eight decimals
    lcpp = o["lcpp"] = round(pct * (0.6 * val + 0.2 * inc + 0.2 * mi), 2)
    sspp = o["sspp"] = bcpp * 0.10 if lcpp / bcpp > 0.90 else bcpp - lcpp
    ssp = o["ssp"] = max((bcpp - lcpp) / bcpp, 0.10)
    adm = d["a"]
    o["state_share"] = round(sspp, 2) * adm
    # targeted assistance, 3317.0217
    idx = med_ww / ww[i]
    cap = 0
    if idx >= 1 and adm >= 200:
        f = 0.05 if adm <= 400 else (0.95 * (adm - 400) / 200 + 0.05 if adm < 600 else 1)
        cap = f * (med_ww - ww[i]) * 0.008
    wpp = round(ww[i] / ta_adm[i], 2)
    wealth = (med_wwpp * 0.014 - wpp * 0.0112) * adm if med_wwpp / wpp >= 0.8 else 0
    o["targeted"] = cap + wealth
    o["special_ed"] = sum(d[f"c{n}"] * m * SABC * ssp for n, m in enumerate(SPED, 1))
    # DPIA, 3317.022(A)(4) with Section 265.215 (FY 2027: 65/35)
    weighted = 0.65 * d["d1a"] + 0.35 * d["d1b"]
    index = (weighted / adm / d["s3"]) ** 2
    o["dpia"] = 422 * index * weighted
    o["el"] = sum(d[f"e{n}"] * m * SABC * ssp for n, m in enumerate(EL, 1))
    units = (85776 * min(max(adm / 3300, 0.5), 8) + 89378 * max(d["f1"] / 140, 0.3) + 80974 * max(d["f2"] / 140, 0.3))
    o["gifted"] = (24 * d["a1"] + 2.5 * adm + units) * ssp
    weighted_cte = sum(d[f"g{n}"] * m * SACTE * ssp for n, m in enumerate(CTE, 1))
    o["cte"] = weighted_cte + 0.0294 * SACTE * ssp * sum(d[f"g{n}"] for n in range(1, 6))
    o["core"] = sum(o[k] for k in ["state_share", "targeted", "special_ed", "dpia", "el", "gifted", "cte"])
    # guarantee, 3317.019(A)(1) and (C)
    gtee = max(d["H2"] - o["core"], 0)
    drop, thr = d["h1"] - d["h2"], max(20, 0.10 * d["h1"])
    if drop >= thr:
        gtee = max(gtee - SABC * (drop - thr), 0)
    o["guarantee"] = gtee
    # transportation, 3317.0212
    per_rider = tr["s1"] * tr["b"]
    per_mile = tr["s2"] * tr["e"] * 180
    share = max(0.5, ssp)
    base = max(per_rider, per_mile) * share
    other = (tr["c"] * 0.35 + tr["d"] * 0.50) * tr["s1"]
    ei = tr["D2"]
    eff = base * (0.15 if ei >= 1.5 else ((ei - 1) * 0.15 / 0.5 if ei >= 1 else 0))
    supp = max((28 - tr["E2"]) / 100, 0) * per_mile * 0.55 * tr["s3"]
    t = base + other + eff + supp
    o["transport_guarantee"] = max(tr["F1"] - t, 0)
    o["transport"] = t + o["transport_guarantee"]
    o["fts"] = max(d["K1"] - (o["core"] + o["guarantee"] + o["transport"]), 0)
    o["base_supp"] = 40 * adm
    o["growth_supp"] = 250 * adm if (d["M1a"] - d["M1b"]) / d["M1b"] >= 0.03 else 0
    o["formula_total"] = sum(o[k] for k in ["core", "guarantee", "transport", "fts", "base_supp", "growth_supp"])
    o1, p, p0 = d["O1"], d["O2"], d["O3"]
    s = lambda v: v if isinstance(v, float) else 0
    elig = s(o1) >= 4 or s(p) >= 3 or (isinstance(p, float) and isinstance(p0, float) and p > p0)
    o["performance"] = adm * 13 * max(s(o1), s(p)) if elig else 0
    cats = [ps[f"Preschool Special Education Category {n} FTE"] for n in range(1, 7)]
    o["preschool"] = 4000 * ps["Preschool Special Education Total FTE"] + sum(
        c * m * SABC * ssp * 0.5 * ps["Proration Factor"] for c, m in zip(cats, SPED))
    o["sped_transport"] = tr["j"] * share * tr["s4"]
    o["total_support"] = o["formula_total"] + o["performance"] + o["preschool"] + o["sped_transport"]
    return o


def published(i):
    d, s, l, b = (T[k][i] for k in ["Detailed_SFPR", "Summary_SFPR", "Local_Capacity", "Base_Cost"])
    return {"agg_base_cost": b["F"], "bcpp": b["G"], "lcpp": l["C7"], "sspp": d["b3"], "ssp": d["b4"],
            "state_share": d["A"], "targeted": d["B"], "special_ed": d["C"], "dpia": d["D"], "el": d["E"],
            "gifted": d["F"], "cte": d["G"], "core": d["H"], "guarantee": d["I"], "transport": d["J"],
            "transport_guarantee": T["Transportation"][i]["F"], "fts": d["K"], "base_supp": d["L"],
            "growth_supp": d["M"], "formula_total": d["N"], "performance": d["O"], "preschool": s["P"],
            "sped_transport": s["Q"], "total_support": s["R"]}


if __name__ == "__main__":
    print(f"rows {len(IRNS)}; median of median incomes {med_income}; 40th ratio {r40:.8f}; "
          f"median weighted wealth {med_ww:.2f}; per pupil {med_wwpp:.2f}")
    for i in EXCLUDED:
        print("excluded:", NAME[i], {k: T["Summary_SFPR"][i][k] for k in ["N", "Q", "R", "V"]})
    R = {i: rebuild(i) for i in IRNS}
    P = {i: published(i) for i in IRNS}
    print("\n== all districts, difference rebuild - published")
    for k in P[IRNS[0]]:
        tol = 0.0001 if k == "ssp" else (0.005 if k in ("bcpp", "lcpp", "sspp") else 1.0)
        miss = [(abs(R[i][k] - P[i][k]), NAME[i], round(R[i][k], 2), P[i][k]) for i in IRNS if abs(R[i][k] - P[i][k]) > tol]
        miss.sort(reverse=True)
        print(f"{k:20s} match {len(IRNS)-len(miss)}/{len(IRNS)}" + (f"  worst {miss[:4]}" if miss else ""))

    print("\n== counselor salary test (guidance line at $68,172.57 instead of $68,712.57)")
    print("aggregate matches within $1:", sum(abs(base_cost(T['Base_Cost'][i], 68172.57)['F'] - P[i]['agg_base_cost']) <= 1 for i in IRNS))

    print("\n== six districts: published / rebuild - published")
    for nm in SIX:
        i = next(i for i in IRNS if NAME[i].startswith(nm))
        d, b, l = T["Detailed_SFPR"][i], T["Base_Cost"][i], T["Local_Capacity"][i]
        print(f"\n-- {NAME[i]} IRN {i} county {d['County Name']}")
        print("inputs:", {"enrolled_adm": d["a"], "bc_adm": b["b"], "buildings": b["a"], "V1": l["V1"], "I1": l["I1"],
                          "I5": l["I5"], "I6": l["I6"], "pct": l["C6"], "ratio": l["C4"], "H2": d["H2"], "K1": d["K1"],
                          "M1": d["M1"], "weighted_dis": d["d1"], "dis_pct": d["d2"], "dis_index": d["d3"],
                          "T": T["Summary_SFPR"][i]["T"], "S": T["Summary_SFPR"][i]["S"], "V": T["Summary_SFPR"][i]["V"]})
        for k, v in P[i].items():
            print(f"  {k:20s} {v:>18,.7f} {R[i][k]-v:>12,.4f}")

    print("\n== statewide counts (excluded rows left out)")
    D_ = [P[i] for i in IRNS]
    print("at 10 percent (published per-pupil state share = 10% of base cost):", sum(abs(p["sspp"] - 0.1 * p["bcpp"]) < 0.01 for p in D_),
          "; lcpp/bcpp>0.90:", sum(p["lcpp"] / p["bcpp"] > 0.90 for p in D_))
    print("local capacity pct 0.025:", sum(T["Local_Capacity"][i]["C6"] >= 0.025 for i in IRNS))
    for k in ["state_share", "targeted", "special_ed", "dpia", "el", "gifted", "cte", "core", "guarantee", "transport",
              "transport_guarantee", "fts", "base_supp", "growth_supp", "formula_total", "performance", "preschool",
              "sped_transport", "total_support"]:
        print(f"  {k:20s} n>0 {sum(p[k] > 0 for p in D_):4d}  total {sum(p[k] for p in D_):>18,.2f}")
    for col, label in [("S", "ESC transfer"), ("T", "other adjustments"), ("U", "total transfers"), ("V", "net state funding")]:
        print(f"  {label:20s} total {sum(T['Summary_SFPR'][i][col] for i in IRNS):,.2f}")
    print("  both guarantees (I>0 and K>0):", sum(p["guarantee"] > 0 and p["fts"] > 0 for p in D_),
          "; neither:", sum(p["guarantee"] == 0 and p["fts"] == 0 for p in D_))
    for k in ["E1", "E2", "E3", "F1", "F2", "F3", "G6", "C1", "C2", "C3", "C4", "C5", "C6"]:
        print(f"  Detailed {k} total {sum(T['Detailed_SFPR'][i][k] for i in IRNS):,.2f}")
    print("  transport supplement total", f"{sum(T['Transportation'][i]['E'] for i in IRNS):,.2f}",
          "efficiency", f"{sum(T['Transportation'][i]['D'] for i in IRNS):,.2f}", "proration s3/s4",
          T["Transportation"][IRNS[0]]["s3"], T["Transportation"][IRNS[0]]["s4"],
          "preschool proration", T["PS_Special_Ed"][IRNS[0]]["Proration Factor"])
    print("  set-aside", f"{sum(T['Other_Adjustments'][i]['E'] for i in IRNS):,.2f}")
    a = sum(T["Detailed_SFPR"][i]["a"] for i in IRNS)
    print("  enrolled ADM", round(a, 2), "bc ADM", round(sum(T['Base_Cost'][i]['b'] for i in IRNS), 2),
          "agg base cost/bc ADM", sum(p['agg_base_cost'] for p in D_) / sum(T['Base_Cost'][i]['b'] for i in IRNS))
    assert abs(R[IRNS[0]]["base_supp"] - P[IRNS[0]]["base_supp"]) < 1
