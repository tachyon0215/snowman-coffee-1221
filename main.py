"""One Image: A Snowman Waiting in Line for Hot Coffee.

Copies the bundled entry.png (1024x1024, under the 1 MiB gate) to the
output directory. Standard library only: the grading environment has
no imaging package, so the image bytes pass through untouched.

The image: a snowman at the front of the coffee-shop queue reaches for
his steaming cup wearing oversized quilted oven mitts he brought from
home, carrot nose drooping in the steam, drips falling into the puddle
under him while two customers wait patiently behind.
"""

import os
import sys


def main():
    base = os.path.dirname(os.path.abspath(__file__))
    out_dir = sys.argv[1] if len(sys.argv) > 1 else os.environ.get(
        "MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(base, "entry.png"), "rb") as f:
        payload = f.read()
    # Gate guard: whole PNG, at most 1 MiB (1024x1024 by construction).
    assert payload[:8] == b"\x89PNG\r\n\x1a\n", "entry.png is not a PNG"
    assert len(payload) <= 1_048_576, "entry.png exceeds the 1 MiB gate"
    dst = os.path.join(out_dir, "entry.png")
    with open(dst, "wb") as f:
        f.write(payload)
    os.chmod(dst, 0o644)
    print(f"wrote {dst} ({len(payload)} bytes)")


if __name__ == "__main__":
    main()
