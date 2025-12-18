#!/usr/bin/env python3
"""
1. Delete empty folders in data/origin
2. Move original dataset directories to data/origin
"""

import os
import shutil
from pathlib import Path

DATASET_ROOT = Path(__file__).parent.parent
CATEGORIES = ['healthy', 'brown_blight', 'red_spot', 'gray_blight', 'algal_spot', 'helopeltis']

def delete_empty_folders(directory):
    """Delete empty folders recursively"""
    deleted_count = 0
    for root, dirs, files in os.walk(directory, topdown=False):
        for dir_name in dirs:
            dir_path = Path(root) / dir_name
            try:
                # Try to remove if empty
                dir_path.rmdir()
                deleted_count += 1
                print(f"  Deleted empty folder: {dir_path.relative_to(DATASET_ROOT)}")
            except OSError:
                # Directory not empty, skip
                pass
    return deleted_count

def move_original_directories():
    """Move original category directories to data/origin"""
    print("Moving original dataset directories to data/origin...")
    
    origin_dir = DATASET_ROOT / 'data' / 'origin'
    origin_dir.mkdir(parents=True, exist_ok=True)
    
    moved_count = 0
    for category in CATEGORIES:
        category_dir = DATASET_ROOT / category
        if category_dir.exists() and category_dir.is_dir():
            target_dir = origin_dir / category
            if target_dir.exists():
                print(f"  Warning: {target_dir} already exists, skipping {category}")
                continue
            
            print(f"  Moving {category}/ to data/origin/{category}/")
            shutil.move(str(category_dir), str(target_dir))
            moved_count += 1
    
    if moved_count == 0:
        print("  No original directories found to move.")
    else:
        print(f"  Moved {moved_count} directories to data/origin/")

def main():
    """Main function"""
    print("=" * 60)
    print("Cleaning up data/origin and moving original datasets...")
    print("=" * 60)
    print()
    
    # Step 1: Delete empty folders in data/origin
    origin_dir = DATASET_ROOT / 'data' / 'origin'
    if origin_dir.exists():
        print("Step 1: Deleting empty folders in data/origin...")
        deleted = delete_empty_folders(origin_dir)
        if deleted > 0:
            print(f"  Deleted {deleted} empty folders.")
        else:
            print("  No empty folders found.")
        print()
    else:
        print("Step 1: data/origin does not exist, creating it...")
        origin_dir.mkdir(parents=True, exist_ok=True)
        print()
    
    # Step 2: Move original directories
    print("Step 2: Moving original dataset directories...")
    move_original_directories()
    print()
    
    print("=" * 60)
    print("Cleanup and move completed!")
    print("=" * 60)

if __name__ == '__main__':
    main()





