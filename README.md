# Lab-Experiment

A home for my Python learning and lab experiments: the snippets from my Python
learning log, plus real Python code from projects I've built.

Everything here is code that actually exists in my notes or projects. Nothing is
filled in with placeholder projects, and planned projects that haven't been
written yet are listed at the bottom instead of being faked.

## Layout

| Path | What it is | Source |
|---|---|---|
| [`learning/snippets/`](learning/snippets/) | Five short Python patterns from the *Snippets & Cheatsheet* in my Python learning log (started Dec 5, 2026) | Python learning log (Notion, mirrored to Obsidian) |
| [`projects/cats-site-python-worker/`](projects/cats-site-python-worker/) | The Python Cloudflare Worker behind my cats site: cat facts, a daily status, and a photo of the day | `python/` folder of the cats site project |

### learning/snippets

| File | What it shows | Needs |
|---|---|---|
| [`01_pathlib_files_and_folders.py`](learning/snippets/01_pathlib_files_and_folders.py) | `pathlib`: build paths, make a folder, loop over `*.png` files | standard library |
| [`02_argparse_cli_arguments.py`](learning/snippets/02_argparse_cli_arguments.py) | `argparse`: positional input, `--out`, `--dpi`, `--dry-run` for the POD resizer | standard library |
| [`03_pillow_fit_on_canvas.py`](learning/snippets/03_pillow_fit_on_canvas.py) | Pillow: fit a design onto a transparent 4500x5400 canvas and save at 300 DPI | Pillow |
| [`04_subprocess_run_command.py`](learning/snippets/04_subprocess_run_command.py) | `subprocess.run` with an argument list (no `shell=True`) to read an image's size and resolution with ImageMagick `identify` | standard library + ImageMagick |
| [`05_requests_simple_get.py`](learning/snippets/05_requests_simple_get.py) | `requests`: a GET with a timeout and `raise_for_status()` | requests |

### projects/cats-site-python-worker

| File | What it does | Needs |
|---|---|---|
| [`python/cats.py`](projects/cats-site-python-worker/python/cats.py) | Plain Python (standard library only): cat ages, an FNV-1a hash that picks the same status and photo for a given UTC date, and the `encyclopedia()` / `daily_photo()` data | standard library |
| [`python/entry.py`](projects/cats-site-python-worker/python/entry.py) | Cloudflare Python Worker entry point that serves `/cats` and `/photo/today` | Cloudflare Python Workers runtime (`workers` module) |

## Setup

```bash
git clone https://github.com/cptn-myl/Lab-Experiment.git
cd Lab-Experiment
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Run the snippets:

```bash
python learning/snippets/01_pathlib_files_and_folders.py
python learning/snippets/02_argparse_cli_arguments.py -h
```

Try the cats logic without Cloudflare:

```bash
cd projects/cats-site-python-worker/python
python3 -c "import cats, json; print(json.dumps(cats.encyclopedia(), indent=2))"
```

Check that every file compiles:

```bash
python3 -m py_compile learning/snippets/*.py projects/cats-site-python-worker/python/*.py
```

## Privacy

- `learning/snippets/05_requests_simple_get.py` uses the placeholder URL
  `https://lab.example.com` instead of the real site from my notes.
- No secrets, tokens, passwords, or `.env` files are stored here. If a future
  lab script needs configuration, it should read it from environment variables
  and ship a `.env.example` with placeholder values only.

## Planned, not written yet

These are projects on my Python roadmap that have no code yet, so they are not
in this repo:

- POD resizer (Pillow): place print-on-demand designs on a 4500x5400, 300 DPI canvas
- Paycheck and bills tracker
- Price watcher
- Home server tools (Raspberry Pi 4B)
