"""The Router's Alibi — make.fun entry.

Writes the winning one-line alibi to entry.txt in the output directory
($MAKEFUN_OUTPUT_DIR, default /output).

Python 3.13 standard library only, no network, deterministic.
"""

import os

# v2 line (revised from v1): "saw" -> "had" (the router owns the queue),
# "begging for signal" -> "begging for Wi-Fi" (router-specific),
# "picked the smart bulb" -> "gave the last bar to a light bulb"
# ("the last bar" is a concrete signal detail only a router would know;
# the dumbest device wins the whole connection — a more specific,
# more absurd betrayal).
LINE = "I had 9,412 devices begging for Wi-Fi and gave the last bar to a light bulb. You were presenting, Angela."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
