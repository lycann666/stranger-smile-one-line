"""One-sentence entry for make.fun: one sentence that makes a stranger smile.

The sentence is a single fixed string: a stranger's smile that looks like
it knows a wonderful secret, and the speaker smiling back just in case the
secret is about them. Warmth first (a shared smile), then wit (the
self-effacing twist), then originality (the secret image, not the usual
"you made my day" line). One sentence, 96 characters, no links, no wallet.
"""

import os
from pathlib import Path

ENTRY = (
    "You smile like you know a wonderful secret, and now I'm smiling too, "
    "just in case it's about me."
)

# The sealed scorer gates on this: UTF-8 text of 1 to 280 characters, not
# only white space, one sentence. Fail loudly here rather than ship an
# entry the gate would list as invalid.
assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 characters"
assert ENTRY.strip(), "entry must not be only white space"
assert "\n" not in ENTRY, "entry must be a single line"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
