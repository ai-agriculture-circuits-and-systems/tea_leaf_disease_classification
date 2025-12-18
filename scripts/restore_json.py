#!/usr/bin/env python3
"""
Restore JSON files from data/origin to tea_leaves/{category}/json/
"""

import shutil
from pathlib import Path

DATASET_ROOT = Path(__file__).parent.parent
CATEGORIES = ['healthy', 'brown_blight', 'red_spot', 'gray_blight', 'algal_spot', 'helopeltis']

def restore_json_files():
    """Restore JSON files from data/origin to tea_leaves/{category}/json/"""
    print("Restoring JSON files to standard structure...")
    
    origin_dir = DATASET_ROOT / 'data' / 'origin'
    
    if not origin_dir.exists():
        print("  data/origin directory does not exist, nothing to restore.")
        return
    
    for category in CATEGORIES:
        origin_cat_dir = origin_dir / category
        target_json_dir = DATASET_ROOT / 'tea_leaves' / category / 'json'
        
        if not origin_cat_dir.exists():
            print(f"  {category}: No origin directory found, skipping...")
            continue
        
        # Create target json directory
        target_json_dir.mkdir(parents=True, exist_ok=True)
        
        # Move JSON files back
        json_files = list(origin_cat_dir.glob('*.json'))
        if json_files:
            print(f"  {category}: Moving {len(json_files)} JSON files from data/origin/{category}/ to tea_leaves/{category}/json/")
            for json_file in json_files:
                target_path = target_json_dir / json_file.name
                shutil.move(str(json_file), str(target_path))
        else:
            print(f"  {category}: No JSON files found in data/origin/{category}/")
    
    print("\nJSON files restored successfully!")

if __name__ == '__main__':
    restore_json_files()





