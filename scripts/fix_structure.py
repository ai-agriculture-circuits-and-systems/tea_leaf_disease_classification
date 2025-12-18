#!/usr/bin/env python3
"""
Fix dataset structure according to requirements:
1. Move original JSON files to data/origin and remove from tea_leaves
2. Split sets files from tea_leaves/sets to each category's sets directory
3. Clean up old scripts
"""

import os
import shutil
from pathlib import Path

DATASET_ROOT = Path(__file__).parent.parent
CATEGORIES = ['healthy', 'brown_blight', 'red_spot', 'gray_blight', 'algal_spot', 'helopeltis']

def task1_move_original_json():
    """Move original JSON files to data/origin and remove from tea_leaves"""
    print("Task 1: Moving original JSON files to data/origin...")
    
    # Create data/origin directory structure
    origin_dir = DATASET_ROOT / 'data' / 'origin'
    origin_dir.mkdir(parents=True, exist_ok=True)
    
    # Check if original category directories still exist
    original_dirs = []
    for category in CATEGORIES:
        old_dir = DATASET_ROOT / category
        if old_dir.exists():
            original_dirs.append(category)
            # Create category directory in data/origin
            (origin_dir / category).mkdir(exist_ok=True)
    
    if not original_dirs:
        print("  No original category directories found, checking tea_leaves...")
        # Move JSON files from tea_leaves to data/origin
        for category in CATEGORIES:
            json_dir = DATASET_ROOT / 'tea_leaves' / category / 'json'
            if json_dir.exists():
                origin_cat_dir = origin_dir / category
                origin_cat_dir.mkdir(exist_ok=True)
                
                json_files = list(json_dir.glob('*.json'))
                if json_files:
                    print(f"  Moving {len(json_files)} JSON files from tea_leaves/{category}/json to data/origin/{category}/")
                    for json_file in json_files:
                        shutil.move(str(json_file), str(origin_cat_dir / json_file.name))
    else:
        # Move from original directories
        for category in original_dirs:
            old_dir = DATASET_ROOT / category
            json_files = list(old_dir.glob('*.json'))
            if json_files:
                print(f"  Moving {len(json_files)} JSON files from {category}/ to data/origin/{category}/")
                for json_file in json_files:
                    shutil.move(str(json_file), str(origin_dir / category / json_file.name))
    
    # Remove JSON directories from tea_leaves
    for category in CATEGORIES:
        json_dir = DATASET_ROOT / 'tea_leaves' / category / 'json'
        if json_dir.exists():
            try:
                json_dir.rmdir()  # Will only remove if empty
                print(f"  Removed empty directory: tea_leaves/{category}/json")
            except OSError:
                # Directory not empty, remove remaining files
                remaining = list(json_dir.glob('*'))
                if remaining:
                    print(f"  Warning: {len(remaining)} files still in {json_dir}, removing...")
                    for f in remaining:
                        f.unlink()
                    json_dir.rmdir()
    
    print("Task 1 completed!\n")

def task2_split_sets_files():
    """Split sets files from tea_leaves/sets to each category's sets directory"""
    print("Task 2: Splitting sets files to category-specific directories...")
    
    sets_dir = DATASET_ROOT / 'tea_leaves' / 'sets'
    if not sets_dir.exists():
        print("  tea_leaves/sets directory does not exist, skipping...")
        return
    
    split_files = ['train.txt', 'val.txt', 'test.txt', 'all.txt', 'train_val.txt']
    
    for split_file in split_files:
        split_path = sets_dir / split_file
        if not split_path.exists():
            continue
        
        print(f"  Processing {split_file}...")
        
        # Read all lines
        with open(split_path, 'r', encoding='utf-8') as f:
            all_lines = [line.strip() for line in f if line.strip()]
        
        # Group by category
        category_lines = {cat: [] for cat in CATEGORIES}
        
        for line in all_lines:
            # Format: category/image_stem
            if '/' in line:
                cat, img_stem = line.split('/', 1)
                if cat in category_lines:
                    category_lines[cat].append(img_stem)  # Only store image stem
        
        # Write to each category's sets directory
        for category in CATEGORIES:
            cat_sets_dir = DATASET_ROOT / 'tea_leaves' / category / 'sets'
            cat_sets_dir.mkdir(exist_ok=True)
            
            cat_lines = category_lines.get(category, [])
            if cat_lines:
                cat_split_path = cat_sets_dir / split_file
                with open(cat_split_path, 'w', encoding='utf-8') as f:
                    f.write('\n'.join(cat_lines) + '\n')
                print(f"    Wrote {len(cat_lines)} entries to {category}/sets/{split_file}")
    
    # Remove the central sets directory
    try:
        shutil.rmtree(sets_dir)
        print(f"  Removed central sets directory: tea_leaves/sets")
    except Exception as e:
        print(f"  Warning: Could not remove {sets_dir}: {e}")
    
    print("Task 2 completed!\n")

def task3_cleanup_scripts():
    """Clean up scripts: move new ones to scripts, delete old ones"""
    print("Task 3: Cleaning up scripts...")
    
    scripts_dir = DATASET_ROOT / 'scripts'
    scripts_dir.mkdir(exist_ok=True)
    
    # Old script to delete
    old_script = DATASET_ROOT / 'generate_annotations.py'
    if old_script.exists():
        print(f"  Deleting old script: {old_script.name}")
        old_script.unlink()
    
    # Check for reorganize_dataset.py and update paths
    reorganize_script = scripts_dir / 'reorganize_dataset.py'
    if reorganize_script.exists():
        print(f"  Updating paths in {reorganize_script.name}...")
        with open(reorganize_script, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Update sets directory path from NEW_CATEGORY / 'sets' to category-specific
        # Actually, reorganize_dataset.py is no longer needed, but we'll keep it for reference
        # Just update the sets directory location
        content = content.replace(
            "sets_dir = DATASET_ROOT / NEW_CATEGORY / 'sets'",
            "# Note: Sets are now in each category's sets/ directory"
        )
        
        with open(reorganize_script, 'w', encoding='utf-8') as f:
            f.write(content)
    
    # Update convert_to_coco.py to use category-specific sets
    convert_script = scripts_dir / 'convert_to_coco.py'
    if convert_script.exists():
        print(f"  Updating paths in {convert_script.name}...")
        with open(convert_script, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Update sets_dir path
        old_path = "sets_dir = root / 'tea_leaves' / 'sets'  # Split files are in tea_leaves/sets/"
        new_path = "sets_dir = category_dir / 'sets'  # Split files are in each category's sets/ directory"
        content = content.replace(old_path, new_path)
        
        # Update split file reading logic to only read image stems (no category prefix)
        old_logic = """            # Load split file
            split_file = sets_dir / f'{split}.txt'
            split_images = set()
            if split_file.exists():
                with open(split_file, 'r', encoding='utf-8') as f:
                    for line in f:
                        line = line.strip()
                        if line:
                            # Split file format: category/image_stem
                            parts = line.split('/')
                            if len(parts) == 2 and parts[0] == category:
                                split_images.add(parts[1])
                print(f"Loaded {len(split_images)} images for {category}/{split}")
            else:
                print(f"Warning: Split file '{split_file}' does not exist, using all images")"""
        
        new_logic = """            # Load split file
            split_file = sets_dir / f'{split}.txt'
            split_images = set()
            if split_file.exists():
                with open(split_file, 'r', encoding='utf-8') as f:
                    for line in f:
                        line = line.strip()
                        if line:
                            # Split file format: image_stem (no category prefix)
                            split_images.add(line)
                print(f"Loaded {len(split_images)} images for {category}/{split}")
            else:
                print(f"Warning: Split file '{split_file}' does not exist, using all images")"""
        
        content = content.replace(old_logic, new_logic)
        
        with open(convert_script, 'w', encoding='utf-8') as f:
            f.write(content)
    
    print("Task 3 completed!\n")

def main():
    """Main function"""
    print("=" * 60)
    print("Fixing dataset structure...")
    print("=" * 60)
    print()
    
    task1_move_original_json()
    task2_split_sets_files()
    task3_cleanup_scripts()
    
    print("=" * 60)
    print("All tasks completed!")
    print("=" * 60)

if __name__ == '__main__':
    main()





