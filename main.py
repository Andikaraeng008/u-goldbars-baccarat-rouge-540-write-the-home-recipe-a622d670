import os

TEXT = (
    "Ruby Amber 10 ml, 20% extrait (inspired-by, not the commercial formula). "
    "Buy pre-diluted accords from a perfumery supplier. Concentrate 2.0 ml: "
    "ambroxan (ambergris note) 0.70, amberwood accord 0.45, jasmine accord 0.25, "
    "saffron accord 0.15, fir balsam 0.15, cedarwood 0.15, "
    "ethyl-maltol solution (sugar note) 0.10, oakmoss accord 0.05. "
    "Add base first, then amberwood/jasmine, saffron last; stir, "
    "add 8.0 ml perfumer's alcohol. Macerate sealed, dark and cool, 4 weeks; "
    "shake daily in week 1. Patch-test, then 1-2 sprays on pulse points; "
    "ready when the alcohol edge is gone. Store upright away from heat/light; "
    "use within 12 months."
)

assert 1 <= len(TEXT) <= 1000
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
