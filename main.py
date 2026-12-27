from pathlib import Path

ENTRY = (
    "Mix 1 cup flour, 3/4 cup milk, 1 egg, 2 tbsp melted butter, 1 tbsp sugar, "
    "2 tsp baking powder, pinch of salt; rest 10 min, fry on medium-low until "
    "bubbles stay open, flip once, stack on a warm plate."
)


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
