# Build notes — kitchen-perfumery
<!-- Authored: candidate angles, gate, and formula audit. -->

Gate verbatim: "A sealed scorer checks that /output/entry.txt is UTF-8 text of 1 to 800 characters, not only white space, and gives the entry a Valid column of 1 or 0."
Real cap is 800 characters (Lesson 40: re-read, do not assume 1000+); entry fills ~99%.

Candidate angles (first discarded per Lesson 7):
1. DISCARDED: generic "sweet vanilla perfume, mix oils and wait" — no grams, no spine, taken by field.
2. 100g batch, all notes equal weight — accents swamp spine, beginner waste.
3. Oil roll-on in fractionated coconut — mutes blackcurrant/pear top, not EDP-like.
4. Ethyl-maltol-only praline shortcut — candy-flat, iris lost.
5. Citrus-bergamot lift — off-brief (not a public note), phototoxicity baggage.
6. 30-day maceration, no tuning — beginner cannot correct praline/patchouli imbalance.
7. 10g trial, 18% concentrate, iris-praline-vanilla-patchouli spine 1.20g/1.80g, day-7 tuning — CHOSEN.
8. Two-bottle top/base layering ritual — clever but steps un-followable in 800 chars.

Formula audit: concentrate .08+.12+.34+.10+.14+.38+.30+.18+.16=1.80g; +8.20g alcohol=10.00g; 18% EDP. Spine (iris+praline+vanilla+patchouli)=1.20g=67% of concentrate; blackcurrant/pear/jasmine/orange-blossom/tonka accents 0.60g. All 9 public notes present. No citrus, so no FCF-bergamot issue. Safety: SDS/IFRA Cat.4, tonka coumarin, floral allergens, 24h patch test, flammability.
Delivery audit (Lesson 41): main.py writes $OUTPUT_DIR/entry.txt (default /output), never print-only, never repo-local.
