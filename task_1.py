"""
Task 1: Recursive file sorting by extension
Рекурсивне копіювання та сортування файлів за розширенням
"""

import sys
import shutil
from pathlib import Path
from typing import Optional


def copy_and_sort_files(source_dir: Path, dest_dir: Path) -> None:
    """
    Recursively copy files from source directory to destination directory,
    sorting them into subdirectories based on file extensions.

    Args:
        source_dir: Path to source directory
        dest_dir: Path to destination directory
    """
    try:
        # Create destination directory if it doesn't exist
        dest_dir.mkdir(parents=True, exist_ok=True)
        print(f"Processing directory: {source_dir}")

        # Iterate through all items in source directory
        for item in source_dir.iterdir():
            try:
                if item.is_dir():
                    # Recursively process subdirectories
                    copy_and_sort_files(item, dest_dir)
                elif item.is_file():
                    # Get file extension (without the dot)
                    extension = item.suffix.lstrip('.').lower() if item.suffix else 'no_extension'

                    # Create subdirectory based on file extension
                    ext_dir = dest_dir / extension
                    ext_dir.mkdir(parents=True, exist_ok=True)

                    # Copy file to the extension-specific subdirectory
                    dest_file = ext_dir / item.name
                    shutil.copy2(item, dest_file)
                    print(f"Copied: {item} -> {dest_file}")

            except PermissionError:
                print(f"Permission denied: {item}")
            except OSError as e:
                print(f"Error processing {item}: {e}")

    except PermissionError:
        print(f"Permission denied accessing directory: {source_dir}")
    except OSError as e:
        print(f"Error processing directory {source_dir}: {e}")


def main():
    """
    Main function that parses command line arguments and starts the file copying process.
    Usage: python task_1.py <source_directory> [destination_directory]
    """
    # Default destination directory name
    DEFAULT_DEST = "dist"

    # Parse command line arguments
    if len(sys.argv) < 2:
        print("Usage: python task_1.py <source_directory> [destination_directory]")
        print(f"If destination directory is not specified, default '{DEFAULT_DEST}' will be used.")
        sys.exit(1)

    source_path = Path(sys.argv[1])

    # Set destination directory (default or specified)
    if len(sys.argv) >= 3:
        dest_path = Path(sys.argv[2])
    else:
        dest_path = Path(DEFAULT_DEST)

    # Validate source directory
    if not source_path.exists():
        print(f"Error: Source directory does not exist: {source_path}")
        sys.exit(1)

    if not source_path.is_dir():
        print(f"Error: Source path is not a directory: {source_path}")
        sys.exit(1)

    # Start the copying and sorting process
    print(f"Source directory: {source_path}")
    print(f"Destination directory: {dest_path}")
    print("-" * 60)

    try:
        copy_and_sort_files(source_path, dest_path)
        print("-" * 60)
        print("File sorting completed successfully!")
    except Exception as e:
        print(f"Fatal error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
