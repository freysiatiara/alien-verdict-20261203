"""One-Star Earth: An Alien's Verdict.

Writes a two-sentence one-star review of planet Earth, filed by a
disappointed alien tourist, to /output/entry.txt (or the resolved
output path). Stdlib only; deterministic output.
"""

import os

ENTRY_TEXT = (
    "I paid for an ocean view and got a brick wall with a postcard of "
    "the sea taped to it, which the manager called local art. "
    "Earth: come for the views, stay because your ship is being towed."
)


def resolve_output_path():
    """Resolve the output path without ever falling back to bare cwd."""
    env_path = os.environ.get("ENTRY_OUTPUT")
    if env_path:
        return env_path
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        base = os.environ.get(var)
        if base:
            return os.path.join(base, "entry.txt")
    return "/output/entry.txt"


def main():
    path = resolve_output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_TEXT)
    os.chmod(path, 0o644)
    # Validation guard: read back the written entry and fail loudly
    # if it is not exactly the approved text, length, or sentence count.
    with open(path, "r", encoding="utf-8", newline="\n") as handle:
        written = handle.read()
    if written != ENTRY_TEXT:
        raise SystemExit(
            "entry mismatch: written text differs from ENTRY_TEXT"
        )
    if not 1 <= len(written) <= 250:
        raise SystemExit(
            "entry length out of range: %d chars" % len(written)
        )
    if written.count(".") > 2:
        raise SystemExit(
            "entry has more than 2 sentences: %d periods" % written.count(".")
        )


if __name__ == "__main__":
    main()
