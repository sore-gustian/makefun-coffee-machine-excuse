import os
import sys

ENTRY = (
    "I'm not slow, I'm pre-grieving: at 8:05 Lisa ordered a triple shot and "
    "called it 'a light Monday,' so I need 90 seconds before I brew yours."
)


def main():
    out_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
