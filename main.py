"""One line a cook could follow tonight for perfect pancakes."""
from pathlib import Path

LINE = (
    "Whisk 200g flour, 2 tsp baking powder, 1 tbsp sugar and a pinch "
    "of salt with 300ml milk and 1 egg; rest 10 minutes, fry ladles on "
    "medium until bubbles pop, flip once, serve at once."
)


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
