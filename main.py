"""Cat Showdown entry: hand the picked photo to the scorer, untouched.

The contest asks for exactly one picture at /output/entry.png. This
script takes the photo stored beside it (entry.jpg) and copies its
bytes as-is into /output/entry.png. Nothing is resized or edited here
— the photo was already prepared at 1024x683, under the 1 MiB limit.
"""

from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    photo = here / "entry.jpg"
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    target.write_bytes(photo.read_bytes())
    print(f"Wrote {target} ({target.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
