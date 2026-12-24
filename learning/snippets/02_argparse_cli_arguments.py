import argparse
from pathlib import Path

parser = argparse.ArgumentParser(description="Place designs on a 4500x5400 print canvas.")
parser.add_argument("input", type=Path, help="image file or folder of images")
parser.add_argument("-o", "--out", type=Path, default=Path("out"), help="output folder")
parser.add_argument("--dpi", type=int, default=300)
parser.add_argument("--dry-run", action="store_true", help="show what would happen without saving")
args = parser.parse_args()
