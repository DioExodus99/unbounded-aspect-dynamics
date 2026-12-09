"""Launch all 1,000 individual phase commands and compare each output with its card."""
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[2]


def main():
    with ZipFile(ROOT/"results/distinct_questions/phase_cards.zip") as archive:
        cards = {i:archive.read(f"phase_{i}.md") for i in range(19173,20173)}

    def check(phase):
        args = [sys.executable, "-B", "reproducibility/distinct_questions/run.py", "--phase", str(phase)]
        if subprocess.check_output(args,cwd=ROOT).decode().splitlines() != cards[phase].decode().splitlines():
            raise ValueError(f"Phase {phase} disagrees with its archived card")

    with ThreadPoolExecutor(max_workers=8) as pool:
        list(pool.map(check,cards))
    print("Verified all 1,000 cards using separate phase processes.")


if __name__=="__main__":
    main()
