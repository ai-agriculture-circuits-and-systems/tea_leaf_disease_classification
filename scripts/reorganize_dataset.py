#!/usr/bin/env python3
"""
Reorganize tea_leaf_disease_classification dataset to standard structure.
"""

import os
import json
import shutil
import random
from pathlib import Path
from PIL import Image

# Dataset configuration
DATASET_ROOT = Path(__file__).parent.parent
OLD_CATEGORIES = ['healthy', 'brown_blight', 'red_spot', 'gray_blight', 'algal_spot', 'helopeltis']
NEW_CATEGORY = 'tea_leaves'
SPLIT_RATIOS = {'train': 0.7, 'val': 0.15, 'test': 0.15}

def get_image_size(image_path):
    """Get image dimensions."""
    try:
        with Image.open(image_path) as img:
            return img.size  # (width, height)
    except Exception as e:
        print(f"Warning: Could not get size for {image_path}: {e}")
        return (512, 512)  # Default size

def json_to_csv(json_path, csv_path, category_id):
    """Convert JSON annotation to CSV format."""
    with open(json_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    if not data.get('annotations'):
        return
    
    ann = data['annotations'][0]
    bbox = ann['bbox']  # [x, y, width, height]
    
    # CSV format: #item,x,y,width,height,label
    csv_content = "#item,x,y,width,height,label\n"
    csv_content += f"0,{bbox[0]:.2f},{bbox[1]:.2f},{bbox[2]:.2f},{bbox[3]:.2f},{category_id}\n"
    
    with open(csv_path, 'w', encoding='utf-8') as f:
        f.write(csv_content)

def reorganize_category(old_category_dir, new_category_dir, category_id):
    """Reorganize a single category."""
    print(f"Processing {old_category_dir.name}...")
    
    # Get all image files
    image_files = []
    for ext in ['.jpg', '.jpeg', '.png', '.bmp']:
        image_files.extend(old_category_dir.glob(f"*{ext}"))
        image_files.extend(old_category_dir.glob(f"*{ext.upper()}"))
    
    print(f"  Found {len(image_files)} images")
    
    # Process each image
    all_images = []
    for img_path in image_files:
        img_stem = img_path.stem
        json_path = old_category_dir / f"{img_stem}.json"
        
        # Move image
        new_img_path = new_category_dir / 'images' / img_path.name
        shutil.copy2(img_path, new_img_path)
        
        # Move JSON if exists
        if json_path.exists():
            new_json_path = new_category_dir / 'json' / json_path.name
            shutil.copy2(json_path, new_json_path)
            
            # Generate CSV
            csv_path = new_category_dir / 'csv' / f"{img_stem}.csv"
            json_to_csv(json_path, csv_path, category_id)
        
        all_images.append(img_stem)
    
    return all_images

def create_labelmap():
    """Create labelmap.json file."""
    labelmap = [
        {
            "object_id": 0,
            "label_id": 0,
            "keyboard_shortcut": "0",
            "object_name": "background"
        },
        {
            "object_id": 1,
            "label_id": 1,
            "keyboard_shortcut": "1",
            "object_name": "healthy"
        },
        {
            "object_id": 2,
            "label_id": 2,
            "keyboard_shortcut": "2",
            "object_name": "brown_blight"
        },
        {
            "object_id": 3,
            "label_id": 3,
            "keyboard_shortcut": "3",
            "object_name": "red_spot"
        },
        {
            "object_id": 4,
            "label_id": 4,
            "keyboard_shortcut": "4",
            "object_name": "gray_blight"
        },
        {
            "object_id": 5,
            "label_id": 5,
            "keyboard_shortcut": "5",
            "object_name": "algal_spot"
        },
        {
            "object_id": 6,
            "label_id": 6,
            "keyboard_shortcut": "6",
            "object_name": "helopeltis"
        }
    ]
    
    labelmap_path = DATASET_ROOT / NEW_CATEGORY / 'labelmap.json'
    with open(labelmap_path, 'w', encoding='utf-8') as f:
        json.dump(labelmap, f, indent=2, ensure_ascii=False)
    
    print(f"Created {labelmap_path}")

def create_splits(all_images_by_category):
    """Create dataset split files."""
    # Combine all images from all categories with category prefix
    all_images = []
    for category, images in all_images_by_category.items():
        for img_stem in images:
            all_images.append(f"{category}/{img_stem}")
    
    # Shuffle
    random.seed(42)
    random.shuffle(all_images)
    
    # Split
    total = len(all_images)
    train_end = int(total * SPLIT_RATIOS['train'])
    val_end = train_end + int(total * SPLIT_RATIOS['val'])
    
    train_images = all_images[:train_end]
    val_images = all_images[train_end:val_end]
    test_images = all_images[val_end:]
    
    # Write split files (in category directory)
    # Note: Sets are now in each category's sets/ directory
    sets_dir.mkdir(exist_ok=True)
    
    with open(sets_dir / 'train.txt', 'w', encoding='utf-8') as f:
        f.write('\n'.join(train_images) + '\n')
    
    with open(sets_dir / 'val.txt', 'w', encoding='utf-8') as f:
        f.write('\n'.join(val_images) + '\n')
    
    with open(sets_dir / 'test.txt', 'w', encoding='utf-8') as f:
        f.write('\n'.join(test_images) + '\n')
    
    with open(sets_dir / 'all.txt', 'w', encoding='utf-8') as f:
        f.write('\n'.join(all_images) + '\n')
    
    with open(sets_dir / 'train_val.txt', 'w', encoding='utf-8') as f:
        f.write('\n'.join(train_images + val_images) + '\n')
    
    print(f"\nCreated split files:")
    print(f"  Train: {len(train_images)} images")
    print(f"  Val: {len(val_images)} images")
    print(f"  Test: {len(test_images)} images")
    print(f"  Total: {total} images")

def main():
    """Main function."""
    print("Reorganizing tea_leaf_disease_classification dataset...")
    print(f"Root: {DATASET_ROOT}")
    
    # Category ID mapping
    category_ids = {
        'healthy': 1,
        'brown_blight': 2,
        'red_spot': 3,
        'gray_blight': 4,
        'algal_spot': 5,
        'helopeltis': 6
    }
    
    # Reorganize each category
    all_images_by_category = {}
    for category in OLD_CATEGORIES:
        old_dir = DATASET_ROOT / category
        new_dir = DATASET_ROOT / NEW_CATEGORY / category
        
        if old_dir.exists():
            images = reorganize_category(old_dir, new_dir, category_ids[category])
            all_images_by_category[category] = images
        else:
            print(f"Warning: {old_dir} does not exist, skipping...")
    
    # Create labelmap
    create_labelmap()
    
    # Create splits
    create_splits(all_images_by_category)
    
    print("\nReorganization complete!")

if __name__ == '__main__':
    main()

