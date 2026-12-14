from pathlib import Path
import shutil
import sys


def get_repo_root() -> Path:
    here = Path(__file__).resolve().parent
    # If scan.py is in scripts/, repo root is parent; if at root, repo root is here
    return here.parent if (here / "Cargo.toml").exists() is False and (here.parent / "Cargo.toml").exists() else here


def main() -> int:
    root = get_repo_root()
    print(f"Dummy scan.py running from: {Path(__file__).resolve()}")
    print(f"Detected repo root: {root}")

    expected_files = [
        "Cargo.toml",
        "src/main.rs",
        "specs/SystemSpec.tla",
        "specs/lean4_proofs.lean",
        "specs/z3_conditions.py",
    ]
    for rel in expected_files:
        exists = (root / rel).exists()
        print(f"[{'OK' if exists else 'MISSING'}] {rel}")

    # Example check for tools you plan to wire later (non-blocking dummy status)
    sample_tools = ["python3", "cargo", "rustc"]
    for tool in sample_tools:
        found = shutil.which(tool) is not None
        print(f"[TOOL {'PRESENT' if found else 'NOT_FOUND'}] {tool}")

    print("Dummy scan completed. Replace with real tool logic when ready.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
  
