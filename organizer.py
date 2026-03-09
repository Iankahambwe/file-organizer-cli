#!/usr/bin/env python3
import os
import shutil
import argparse
from pathlib import Path

FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp"],
    "Videos": [".mp4", ".mov", ".avi", ".mkv", ".flv"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".pptx", ".csv"],
    "Audio": [".mp3", ".wav", ".aac", ".flac"],
    "Archives": [".zip", ".tar", ".gz", ".rar", ".7z"],
    "Code": [".py", ".js", ".html", ".css", ".json", ".ts", ".java"],
}

def get_category(extension):
    for category, extensions in FILE_TYPES.items():
        if extension.lower() in extensions:
            return category
    return "Others"

def organize_folder(folder_path, dry_run=False):
    folder = Path(folder_path)

    if not folder.exists():
        print(f"❌ Folder not found: {folder_path}")
        return

    files = [f for f in folder.iterdir() if not f.is_dir()]

    if not files:
        print("⚠️  No files found in the folder.")
        return

    print(f"\n📂 Organizing: {folder}\n")

    for file in files:
        category = get_category(file.suffix)
        destination = folder / category / file.name

        if dry_run:
            print(f"  [preview] {file.name}  →  {category}/")
        else:
            (folder / category).mkdir(exist_ok=True)
            shutil.move(str(file), str(destination))
            print(f"  ✅ Moved: {file.name}  →  {category}/")

    print("\n🎉 Done!")

def main():
    parser = argparse.ArgumentParser(
        description="📁 File Organizer CLI - Organize your files by type"
    )
    parser.add_argument("folder", help="Path to the folder you want to organize")
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview changes without moving any files"
    )

    args = parser.parse_args()
    organize_folder(args.folder, dry_run=args.dry_run)

if __name__ == "__main__":
    main()