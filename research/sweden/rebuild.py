"""Rebuild published Swedish amounts from published inputs. Run: python3 -I research/sweden/rebuild.py
Inputs are read from research/sweden/source-text/ (SCB extracts); per-pupil parts are typed from the
Flen and Stockholm documents named below."""
import re
from pathlib import Path

D = Path(__file__).resolve().parent / "source-text"
scb = (D / "a-scb-kommun-2027.txt").read_text()
t2 = scb.split("===== Tabell 2")[1].split("===== Tabell 3")[0]

def row(name):
    line = next(l for l in t2.splitlines() if f": A={name} |" in l)
    return {k: float(v) for k, v in re.findall(r"\| ([A-Z])=(-?[\d.]+)", line)}

guarantee = 1.15 * row("Hela riket")["D"]  # 115% of the national average tax base per resident
print(f"Guaranteed tax base per resident 2027: {guarantee:,.0f} kr")
print("\nIncome equalization 2027, kr per resident")
for name in ["Stockholm", "Danderyd", "Flen", "Uppsala"]:
    r = row(name)
    gap = guarantee - r["D"]
    rate = r["H"] if gap > 0 else r["I"]  # 95% county rate for a grant, 85% for a fee
    got = gap * rate / 100
    print(f"{name:10} published {r['J']:>9,.0f}  computed {got:>11,.1f}  difference {got - r['J']:+.1f}  (rate {rate}%)")
    assert abs(got - r["J"]) < 2, name

print("\nFlen 2027, independent school: teaching + meals + materials + premises + pupil health, +3% admin, +6% VAT")
for label, parts, published in [
    ("preschool class", [26121, 10451, 1097, 21525, 6911, -1344], 70706),
    ("years 1-6", [54481, 10451, 3734, 27418, 6911, -1957], 110314),
    ("years 7-9", [59862, 10451, 3734, 27418, 6911, -1957], 116189),
]:
    base = sum(parts)
    total = base + round(base * 0.03)
    got = total + round(total * 0.06)
    print(f"{label:16} published {published:>8,}  computed {got:>8,}  difference {got - published:+}")
    assert abs(got - published) <= 1, label

print("\nStockholm 2027, independent school: flat amount per pupil (admin included) + 6% VAT")
for term, flat, published in [
    ("spring 0-3", 105519, 111850), ("spring 4-6", 107125, 113553), ("spring 7-9", 124591, 132066),
    ("autumn 0-3", 107165, 113595), ("autumn 4-6", 108796, 115324), ("autumn 7-9", 131880, 139793),
]:
    got = round(flat * 1.06)
    print(f"{term:16} published {published:>8,}  computed {got:>8,}  difference {got - published:+}")
    assert abs(got - published) <= 1, term
