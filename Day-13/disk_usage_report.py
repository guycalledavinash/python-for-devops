"""Report regular files in a directory that exceed a size threshold."""

import argparse
import os
from pathlib import Path


def non_negative_number(value):
    number = float(value)
    if number < 0:
        raise argparse.ArgumentTypeError("--min-mb must be zero or greater")
    return number


def find_large_files(directory, minimum_bytes):
    matches = []

    def report_error(error):
        print(f"Skipping inaccessible path: {error.filename}")

    for root, directories, files in os.walk(directory, onerror=report_error):
        directories[:] = [name for name in directories if not (Path(root) / name).is_symlink()]
        for name in files:
            path = Path(root) / name
            try:
                if path.is_symlink():
                    continue
                size = path.stat().st_size
            except OSError as error:
                print(f"Skipping inaccessible file {path}: {error}")
                continue
            if size >= minimum_bytes:
                matches.append((size, path))

    return sorted(matches, key=lambda match: match[0], reverse=True)


parser = argparse.ArgumentParser(description="List files larger than a size threshold.")
parser.add_argument("directory", type=Path, help="Directory to scan recursively")
parser.add_argument("--min-mb", type=non_negative_number, default=100, help="Minimum file size in MB (default: 100)")
args = parser.parse_args()

if not args.directory.is_dir() or args.directory.is_symlink():
    parser.error(f"directory does not exist or is not accessible: {args.directory}")

files = find_large_files(args.directory, args.min_mb * 1024 * 1024)
if not files:
    print(f"No files at or above {args.min_mb:g} MB were found in {args.directory}.")
else:
    for size, path in files:
        print(f"{size / (1024 * 1024):.2f} MB  {path}")

