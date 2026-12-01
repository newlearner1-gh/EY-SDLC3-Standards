from __future__ import annotations

import argparse
import json
import logging
import sys
from pathlib import Path
from typing import Sequence


REQUIRED_FILES = (
    ".github/copilot-instructions.md",
    ".github/instructions/backend.instructions.md",
    ".github/instructions/frontend.instructions.md",
    ".github/instructions/security.instructions.md",
    ".github/instructions/testing.instructions.md",
    ".github/workflows/ci.yml",
    "docs/architecture-baseline.md",
    "docs/coding-standards.md",
    "docs/delivery-and-ci.md",
    "docs/requirements-traceability.md",
    "docs/release-evidence.md",
    "docs/sdlc-lifecycle.md",
    "docs/security-guardrails.md",
    "docs/testing-strategy.md",
)


def validate_framework(root: Path) -> list[str]:
    root = root.resolve()
    missing = [relative for relative in REQUIRED_FILES if not (root / relative).is_file()]
    if missing:
        raise FrameworkValidationError(
            "REQUIRED_FILES_MISSING",
            "Missing required framework files: " + ", ".join(missing),
        )

    for relative in REQUIRED_FILES:
        path = root / relative
        if not path.read_text(encoding="utf-8").strip():
            raise FrameworkValidationError(
                "EMPTY_REQUIRED_FILE",
                f"Required file is empty: {relative}",
            )
    return list(REQUIRED_FILES)


class FrameworkValidationError(Exception):
    def __init__(self, code: str, message: str) -> None:
        super().__init__(message)
        self.code = code
        self.message = message


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Validate the EY SDLC Level 3 framework")
    parser.add_argument("--root", default=".", help="Framework repository root")
    parser.add_argument("--json", action="store_true", help="Emit JSON")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
    try:
        files = validate_framework(Path(args.root))
        if args.json:
            print(json.dumps({"valid": True, "files": files}, sort_keys=True))
        else:
            logging.info("Validated %d required framework files", len(files))
        return 0
    except (FrameworkValidationError, OSError, UnicodeDecodeError) as error:
        code = getattr(error, "code", "VALIDATION_ERROR")
        message = getattr(error, "message", str(error))
        if args.json:
            print(json.dumps({"valid": False, "error": code, "message": message}, sort_keys=True))
        else:
            logging.error("%s: %s", code, message)
        return 1


if __name__ == "__main__":
    sys.exit(main())
