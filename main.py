"""Write the one-line recipe entry to /output/entry.txt (offline)."""
import os

ENTRY = "My 11pm cheesecake: 170g Greek yogurt + 1/2 scoop vanilla whey stirred thick, 100g frozen berries microwaved 60s into jam, graham crumbs. 29g protein, 3 min; whey first, no clumps."


def main() -> None:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(folder, exist_ok=True)
    except OSError:
        folder = os.getcwd()
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
