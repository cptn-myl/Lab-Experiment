from pathlib import Path

src = Path.home() / "designs"          # ~/designs
out = src / "print-ready"
out.mkdir(exist_ok=True)

for f in sorted(src.glob("*.png")):
    print(f.name, f.stem, f.suffix)    # design.png  design  .png
    target = out / f"{f.stem}_4500x5400.png"
