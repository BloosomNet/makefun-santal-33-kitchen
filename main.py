import os

TEXT = """Santal 33 at the Kitchen Table (inspired-by)
100g batch (~17% EDP): sandalwood accord 6.0g, cedarwood 3.0g, ambrox 2.5g, iris accord 1.5g, cardamom 1.2g, leather accord 1.0g, papyrus accord 1.0g, violet accord 0.8g, dipropylene glycol 3.0g, perfumer's alcohol 80.0g = 100.0g. Use cosmetic-grade materials within supplier IFRA/skin limits; pre-dilute if needed, topping up with alcohol.
1) Weigh on a 0.01g scale into glass; dissolve ambrox in glycol.
2) Stir sandalwood, cedar, leather, papyrus 1 min; add iris/violet, cardamom last.
3) Add alcohol slowly, stir, funnel into dark glass and cap tightly.
4) Label/date it. Macerate/cure cool/dark 21-28 days: shake 10 sec daily week 1, then weekly. Rest 48h; coffee-filter if cloudy. Cardamom sparkles over creamy sandalwood, powdery iris/violet, dry papyrus-leather.
Safety: flammable; keep from flames/children, never ingest. Patch-test 1 drop inside elbow, wait 24-48h; skip if red/itchy/burning. Avoid eyes, broken/freshly shaved skin."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
