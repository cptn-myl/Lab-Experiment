# Cats site: Python Worker

The Python half of my cats site. It is a second Cloudflare Worker, written in
Python, that the main site Worker calls through a service binding. It has no
public route of its own.

Copied unchanged from the `python/` folder of the cats site project.

## Files

| File | What it does |
|---|---|
| [`python/cats.py`](python/cats.py) | Ordinary Python, standard library only. Holds the cat facts, works out ages, and uses an FNV-1a hash (`stable_index`) so the same UTC date always picks the same status and photo of the day. Exposes `encyclopedia()` and `daily_photo()`. |
| [`python/entry.py`](python/entry.py) | The Worker entry point (`Default(WorkerEntrypoint)`). Serves `/cats` and `/photo/today` as JSON and returns 404 for anything else. Imports the Cloudflare `workers` module, so it only runs on Cloudflare. |

## Routes

| Path | Returns |
|---|---|
| `/cats` | `cats.encyclopedia()`: today's date, each cat's info, age, daily status, and the daily photo |
| `/photo/today` | `cats.daily_photo()` |

## Try it locally

`cats.py` doesn't need Cloudflare:

```bash
cd python
python3 -c "import cats, json; print(json.dumps(cats.encyclopedia(), indent=2))"
python3 -c "import cats; print(cats.daily_photo())"
```

## Notes

- The cats' birthdays in `cats.py` are year-only stand-ins (1 January), as the
  comments in the file explain. They are not the real birthdays.
- The photo paths in `cats.py` point at images in the site's `public/` folder,
  which is not part of this repo.
- The Worker needs its Wrangler config from the cats site project to deploy;
  that config isn't included here.
