"""Funniest CAPTCHA One-Liner: the test is passed, the bicycles are
offended, and the website still will not believe you are human.
"""

import os

LINE = (
    "Select all images with bicycles: I did, and now the site thinks I'm "
    "a robot and the bicycles think I'm a stalker."
)


def prove_i_am_human() -> None:
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if target_dir:
        os.makedirs(target_dir, exist_ok=True)
        with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)  # the entry: one line, 113 characters


if __name__ == "__main__":
    prove_i_am_human()
