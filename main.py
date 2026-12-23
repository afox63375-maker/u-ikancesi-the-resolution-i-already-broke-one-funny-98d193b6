"""Write one funny line about a New Year's resolution already broken.

The joke: the resolution was to live in the moment, and it died at
midnight itself — the moment was watched through a phone screen,
recorded as fireworks footage destined to be deleted in March when
storage runs short. The confession lands on that last, very ordinary
detail.
"""

import os

LINE = (
    "I resolved to live in the moment, so I watched midnight through "
    "my phone, filming fireworks I'll delete in March for storage."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
