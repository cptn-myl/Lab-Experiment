# Learning

Snippets copied from the **Snippets & Cheatsheet** in my Python learning log
(the same text is in Notion and in my Obsidian vault). They are starter patterns
for the POD resizer, the first project on the roadmap.

The code is copied as written in the notes. The only change is in
`05_requests_simple_get.py`, where the real site URL was replaced with
`https://lab.example.com`.

## Snippets

| # | File | Topic |
|---|---|---|
| 01 | [`snippets/01_pathlib_files_and_folders.py`](snippets/01_pathlib_files_and_folders.py) | pathlib paths, `mkdir`, `glob` |
| 02 | [`snippets/02_argparse_cli_arguments.py`](snippets/02_argparse_cli_arguments.py) | argparse command-line arguments |
| 03 | [`snippets/03_pillow_fit_on_canvas.py`](snippets/03_pillow_fit_on_canvas.py) | Pillow: fit on a canvas, keep transparency, set DPI |
| 04 | [`snippets/04_subprocess_run_command.py`](snippets/04_subprocess_run_command.py) | subprocess with an argument list |
| 05 | [`snippets/05_requests_simple_get.py`](snippets/05_requests_simple_get.py) | requests GET with timeout |

## Notes from the cheatsheet

**Virtual environment on Debian/Parrot**

```bash
sudo apt install python3-venv python3-pip   # once, if missing
mkdir -p ~/projects/pod-resizer && cd ~/projects/pod-resizer
python3 -m venv .venv
source .venv/bin/activate          # prompt shows (.venv)
pip install pillow
pip freeze > requirements.txt      # save the list of installed packages
deactivate                         # leave the venv
```

If plain `pip install` says **error: externally-managed-environment**, that's
Debian protecting its system Python. Install inside a venv (above), or use the
distro package instead, e.g. `sudo apt install python3-pil` for Pillow. Don't
use `--break-system-packages`.

**argparse:** run it with `python pod_resizer.py ~/designs -o ~/designs/print-ready --dry-run`.
`python pod_resizer.py -h` prints the help. (Snippet 02 only sets up the parser;
the resizer itself isn't written yet.)

**Pillow:** `thumbnail` only shrinks, so a small design stays small (it won't be
upscaled and blurred). Check the result with
`identify -verbose out.png | grep -i resolution` (ImageMagick).

**subprocess:** pass the command as a list of arguments (no `shell=True`) so
filenames with spaces are safe.

**requests:** install with `pip install requests` inside the venv, or
`sudo apt install python3-requests`.
