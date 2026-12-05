import os
import shutil
from pathlib import Path

# File categories and extensions
FILE_TYPES = {
    "Documents": [
        ".pdf", ".doc", ".docx", ".txt",
        ".ppt", ".pptx", ".xls", ".xlsx"
    ],
    "Images": [
        ".jpg", ".jpeg", ".png", ".gif",
        ".bmp", ".webp", ".svg"
    ],
    "Videos": [
        ".mp4", ".mkv", ".avi", ".mov"
    ],
    "Archives": [
        ".zip", ".rar", ".7z", ".tar", ".gz"
    ],
    "Code": [
        ".py", ".cpp", ".c", ".java",
        ".html", ".css", ".js", ".php"
    ]
}


def get_category(extension):
    """Return a folder category based on the file extension."""
    for category, extensions in FILE_TYPES.items():
        if extension.lower() in extensions:
            return category
    return "Others"


def get_unique_path(destination):
    """Avoid overwriting a file if its name already exists."""
    if not destination.exists():
        return destination

    counter = 1
    while True:
        new_name = f"{destination.stem}_{counter}{destination.suffix}"
        new_path = destination.with_name(new_name)
        if not new_path.exists():
            return new_path
        counter += 1


def organize_files(folder_path):
    """Organize files in the selected folder into category subfolders."""
    folder = Path(folder_path)

    if not folder.is_dir():
        print("Error: Invalid folder path!")
        return

    moved = 0
    failed = 0

    print("\\nStarting File Organizer...")
    print("-" * 40)

    try:
        with os.scandir(folder) as entries:
            for entry in entries:
                # Skip directories and symbolic links.
                if not entry.is_file(follow_symlinks=False):
                    continue

                source = Path(entry.path)

                try:
                    category = get_category(source.suffix)
                    destination_folder = folder / category
                    destination_folder.mkdir(parents=True, exist_ok=True)

                    destination = get_unique_path(
                        destination_folder / source.name
                    )

                    shutil.move(str(source), str(destination))
                    print(f"Moved: {source.name} -> {category}")
                    moved += 1

                except PermissionError:
                    print(f"Permission denied: {source.name}")
                    failed += 1

                except (OSError, shutil.Error) as error:
                    print(f"Could not move {source.name}: {error}")
                    failed += 1

    except PermissionError:
        print("Permission denied: Cannot access this folder.")
        return

    print("\\n" + "=" * 40)
    print("       FILE ORGANIZER SUMMARY")
    print("=" * 40)
    print(f"Successfully moved : {moved}")
    print(f"Failed             : {failed}")
    print("=" * 40)
    print("Organization completed!")


if __name__ == "__main__":
    folder_path = input("Enter folder path to organize: ").strip().strip('"')
    organize_files(folder_path)
