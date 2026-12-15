# Authored for kitchen-perfumery: iris-praline spine, 10g trial batch.
import os

ENTRY = (
    "La Vie-inspired EDP, 10.00g trial first. 0.01g scale; %=finished: "
    "blackcurrant accord .08g/.8%, pear accord .12g/1.2%, iris accord .34g/3.4%, "
    "jasmine absolute .10g/1.0%, orange-blossom absolute .14g/1.4%, "
    "praline accord .38g/3.8%, vanilla absolute .30g/3.0%, patchouli oil .18g/1.8%, "
    "tonka absolute .16g/1.6% (=1.80g/18%; iris-praline-vanilla-patchouli spine 1.20g). "
)
ENTRY += (
    "Add perfumer's alcohol 96% 8.20g/82% last in amber glass; stir 2min, cap, "
    "macerate dark/cool 14d, shake 10s daily d1-7. Day7: praline burying iris? "
    "+iris .03g/alcohol .14g; patchouli earthy? +vanilla .02g/alcohol .09g. "
    "Rest 48h, decant; scale x3 only if day14 delights. Safety: check SDS/IFRA "
    "Cat.4 (tonka coumarin, floral allergens); patch-test elbow 24h, stop if "
    "red/itchy; flammable; no flame, avoid eyes/children, never ingest."
)

# Gate verbatim: A sealed scorer checks that /output/entry.txt is UTF-8 text of 1 to 800 characters, not only white space
assert 1 <= len(ENTRY) <= 800 and ENTRY.strip(), len(ENTRY)
assert abs((0.08+0.12+0.34+0.10+0.14+0.38+0.30+0.18+0.16) - 1.80) < 1e-9

def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
