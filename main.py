"""One-sentence morning-lie entry for make.fun (stdlib only)."""

import os

LINE = "If I get up now, I'll have a real breakfast, a calm shower, and absolutely no running for the bus in yesterday's shirt."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
