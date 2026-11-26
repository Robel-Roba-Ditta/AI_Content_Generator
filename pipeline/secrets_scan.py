"""Refuse to pass `make check` if a secret is about to be committed.

Three checks over every file git would track:

1. .env must be ignored by git.
2. No file may contain a value that is set in the local .env.
3. No file may contain text shaped like a known provider key.
"""

from __future__ import annotations

import re
import subprocess

from dotenv import dotenv_values

from .common import config

PATTERNS = {
    "Google API key (AIza)": re.compile(r"AIza[0-9A-Za-z_\-]{35}"),
    "Google API key (AQ)": re.compile(r"AQ\.[0-9A-Za-z_\-]{30,}"),
    "Cloudflare API token": re.compile(r"cfut_[0-9A-Za-z_\-]{20,}"),
    "Kaggle API token": re.compile(r"KGAT_[0-9A-Za-z]{20,}"),
    "Hugging Face token": re.compile(r"hf_[0-9A-Za-z]{30,}"),
    "GitHub token": re.compile(r"gh[pousr]_[0-9A-Za-z]{30,}"),
    "private key": re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
}


# Values in .env that are public identifiers, not credentials. The Kaggle
# username is part of every job reference ("user/slug") written to runs.jsonl.
PUBLIC_IDENTIFIERS = {"KAGGLE_USERNAME"}
FALLBACK_IGNORE_DIRS = {
    ".git",
    ".venv",
    ".cache",
    "__pycache__",
    ".pytest_cache",
    ".ruff_cache",
    "local",
    ".vscode",
    ".idea",
}
FALLBACK_IGNORE_FILES = {".env", "kaggle.json", "access_token", ".DS_Store", "Thumbs.db", "desktop.ini"}


def _git(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(["git", *args], cwd=config.ROOT, capture_output=True, text=True)


def _has_git() -> bool:
    return (config.ROOT / ".git").exists() and _git("rev-parse", "--is-inside-work-tree").returncode == 0


def candidate_files() -> list[str]:
    """Tracked files plus untracked files that are not ignored.

    Falls back to a safe directory walk when .git is not initialized yet so the
    scan never silently passes with 0 files checked.
    """
    if _has_git():
        listed = _git("ls-files", "-co", "--exclude-standard")
        if listed.returncode == 0:
            return [line for line in listed.stdout.splitlines() if line.strip()]

    files: list[str] = []
    for path in sorted(config.ROOT.rglob("*")):
        if not path.is_file():
            continue
        rel = path.relative_to(config.ROOT)
        if any(part in FALLBACK_IGNORE_DIRS for part in rel.parts):
            continue
        if rel.name in FALLBACK_IGNORE_FILES or (rel.name.startswith(".env.") and rel.name != ".env.example"):
            continue
        if rel.as_posix().startswith("outputs/final/") and rel.suffix == ".mp4":
            continue
        files.append(rel.as_posix())
    return files


def scan() -> list[str]:
    problems: list[str] = []

    if (config.ROOT / ".env").exists() and _has_git() and _git("check-ignore", "-q", ".env").returncode != 0:
        problems.append(".env exists but is not ignored by git")

    local_values = {
        name: value.strip()
        for name, value in dotenv_values(config.ROOT / ".env").items()
        if value and len(value.strip()) >= 12 and name not in PUBLIC_IDENTIFIERS
    }

    for name in candidate_files():
        path = config.ROOT / name
        if not path.is_file() or path.stat().st_size > 5_000_000:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue  # binary media
        for label, pattern in PATTERNS.items():
            if pattern.search(text):
                problems.append(f"{name}: contains something shaped like a {label}")
        for key_name, value in local_values.items():
            if value in text:
                problems.append(f"{name}: contains the value of {key_name} from .env")
    return problems


def main() -> int:
    problems = scan()
    if problems:
        print("Secret scan FAILED:")
        for problem in problems:
            print(f"  - {problem}")
        return 1
    print(f"Secret scan passed ({len(candidate_files())} files checked).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
