#!/usr/bin/env python3
"""
Script to analyze file prefixes in Downloads folder.
Extracts the first substring before "-" from each filename,
then displays the top 20 most common prefixes with their file counts and listings.
"""

from pathlib import Path
from collections import defaultdict, Counter
import os
import re


def is_date_format(filename: str) -> bool:
    """Check if filename starts with YYYY-MM-DD format."""
    return bool(re.match(r'^\d{4}-\d{2}-\d{2}', filename))


def get_prefix(filename: str) -> str:
    """
    Extract the prefix from a filename (part before first "-").
    Returns the trimmed prefix, or the full filename if no "-" exists.
    """
    if "-" in filename:
        prefix = filename.split("-")[0].strip()
        return prefix if prefix else filename
    return filename


def main():
    # Get the Downloads folder
    downloads_path = Path.home() / "Downloads"
    
    if not downloads_path.exists():
        print(f"Error: {downloads_path} does not exist")
        return
    
    # Group files by prefix
    prefix_files = defaultdict(list)
    
    # Scan all files in Downloads (not directories)
    for item in downloads_path.iterdir():
        if item.is_file():
            # Skip files with YYYY-MM-DD format
            if is_date_format(item.name):
                continue
            prefix = get_prefix(item.name)
            prefix_files[prefix].append(item.name)
    
    # Count prefixes and get top 20
    prefix_counts = Counter({prefix: len(files) for prefix, files in prefix_files.items()})
    top_20 = prefix_counts.most_common(20)
    
    # Display results
    print(f"\n{'='*80}")
    print(f"Top 20 Most Common File Prefixes in {downloads_path}")
    print(f"{'='*80}\n")
    
    for rank, (prefix, count) in enumerate(top_20, 1):
        print(f"{rank:2}. Prefix: '{prefix}' ({count} files)")
        print(f"    Files:")
        for filename in sorted(prefix_files[prefix])[:10]:  # Show first 10 files
            print(f"      • {filename}")
        if len(prefix_files[prefix]) > 10:
            remaining = len(prefix_files[prefix]) - 10
            print(f"      ... and {remaining} more files")
        print()


if __name__ == "__main__":
    main()
