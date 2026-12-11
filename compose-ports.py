import sys
from pathlib import Path

def main():
    if len(sys.argv) != 2:
        print("usage: python compose-ports.py <file>", file=sys.stderr)
        return 2
    rows = []
    service = ""
    for n, raw in enumerate(Path(sys.argv[1]).read_text(encoding="utf-8").splitlines(), 1):
        stripped = raw.strip()
        if raw.startswith("  ") and not raw.startswith("    ") and stripped.endswith(":"):
            service = stripped[:-1]
        if "0.0.0.0:" in stripped or "/var/run/docker.sock" in stripped:
            rows.append(f"{service or '?'}:{n} {stripped}")
    if not rows:
        print("compose-ports: none")
        return 0
    print("\n".join(rows))
    return 1

if __name__ == "__main__":
    raise SystemExit(main())
