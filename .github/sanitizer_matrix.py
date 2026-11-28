"""Select SDK sanitizer builds while preserving the default full release matrix."""

import argparse
import json

SANITIZERS = ("asan", "msan", "lsan", "tsan", "ubsan")
MEMORY_OPTIONS = (
    "handle_segv=0:detect_leaks=1:detect_stack_use_after_return=0:"
    "disable_coredump=0:abort_on_error=1"
)
OTHER_OPTIONS = "handle_segv=0:disable_coredump=0:abort_on_error=1"


def build_matrix(selected):
    names = SANITIZERS if selected == "all" else (selected,)
    return {
        "info": [
            {
                "out_dir": f"Release{name.upper()}X64",
                "build_sanitizer_flag": "tsan dart" if name == "tsan" else name,
                # Dart's LSAN runtime reads ASAN_OPTIONS.
                "options_prefix": "ASAN" if name == "lsan" else name.upper(),
                "options_value": MEMORY_OPTIONS if name in ("asan", "msan", "lsan") else OTHER_OPTIONS,
                "experimental": name in ("tsan", "ubsan"),
            }
            for name in names
        ]
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sanitizer", choices=("all",) + SANITIZERS)
    args = parser.parse_args()
    print("matrix=" + json.dumps(build_matrix(args.sanitizer)))
