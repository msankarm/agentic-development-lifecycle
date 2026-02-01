from __future__ import annotations
import subprocess
import sys

def main():
    print("Running ADLC smoke test...")
    p = subprocess.run([sys.executable, "-m", "src.main"], capture_output=True, text=True)
    print(p.stdout)
    if p.returncode != 0:
        print(p.stderr)
        raise SystemExit(p.returncode)
    print("Smoke test OK.")

if __name__ == "__main__":
    main()
