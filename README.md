# Tea Leaf Disease Classification

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)
[![Version](https://img.shields.io/badge/version-1.0.0-blue.svg)](https://github.com)

Tea leaf disease classification dataset for computer vision and deep learning research in agricultural applications. This dataset contains high-resolution images of tea leaves, including healthy samples and various disease conditions, annotated for classification tasks.

- Project page: ``

## TL;DR

- Task: classification (six classes: `healthy`, `brown_blight`, `red_spot`, `gray_blight`, `algal_spot`, `helopeltis`)
- Modality: RGB
- Platform: handheld/field
- Real/Synthetic: real
- Images: 5,867 labeled images
- Classes: 6
- Resolution: 256×256 pixels
- Annotations: COCO JSON (image-level via full-image boxes)
- License: CC BY 4.0 (see LICENSE)
- Citation: see below

## Table of contents

- [Download](#download)
- [Dataset structure](#dataset-structure)
- [Sample images](#sample-images)
- [Annotation schema](#annotation-schema)
- [Stats and splits](#stats-and-splits)
- [Quick start](#quick-start)
- [Evaluation and baselines](#evaluation-and-baselines)
- [Datasheet (data card)](#datasheet-data-card)
- [Known issues and caveats](#known-issues-and-caveats)
- [License](#license)
- [Citation](#citation)
- [Changelog](#changelog)
- [Contact](#contact)

## Download

- Original dataset: ``
- This repo hosts structure and conversion scripts only; place the downloaded folders under this directory.
- Local license file: see `LICENSE` (CC BY 4.0).

## Dataset structure

This dataset follows the standardized dataset structure specification with subcategory organization:

```
tea_leaf_disease_classification/
├── tea_leaves/                  # Main category directory
│   ├── healthy/                 # Healthy tea leaves
│   │   ├── csv/                 # CSV annotations per image
│   │   ├── json/                # JSON annotations per image
│   │   ├── images/             # Healthy images
│   │   ├── sets/                # Dataset splits for this category
│   │   │   ├── train.txt
│   │   │   ├── val.txt
│   │   │   ├── test.txt
│   │   │   ├── all.txt
│   │   │   └── train_val.txt
│   │   └── segmentations/       # (empty, no segmentation masks)
│   ├── brown_blight/            # Brown blight disease
│   │   ├── csv/
│   │   ├── json/
│   │   ├── images/
│   │   ├── sets/
│   │   └── segmentations/
│   ├── red_spot/                # Red spot disease
│   │   ├── csv/
│   │   ├── json/
│   │   ├── images/
│   │   ├── sets/
│   │   └── segmentations/
│   ├── gray_blight/             # Gray blight disease
│   │   ├── csv/
│   │   ├── json/
│   │   ├── images/
│   │   ├── sets/
│   │   └── segmentations/
│   ├── algal_spot/              # Algal spot disease
│   │   ├── csv/
│   │   ├── json/
│   │   ├── images/
│   │   ├── sets/
│   │   └── segmentations/
│   ├── helopeltis/              # Helopeltis damage
│   │   ├── csv/
│   │   ├── json/
│   │   ├── images/
│   │   ├── sets/
│   │   └── segmentations/
│   └── labelmap.json            # Label mapping (healthy=1, brown_blight=2, red_spot=3, gray_blight=4, algal_spot=5, helopeltis=6)
├── data/                        # Original data directory
│   └── origin/                  # Original JSON annotation files
│       ├── healthy/
│       ├── brown_blight/
│       ├── red_spot/
│       ├── gray_blight/
│       ├── algal_spot/
│       └── helopeltis/
├── annotations/                 # COCO format JSON (generated)
│   ├── healthy_instances_train.json
│   ├── healthy_instances_val.json
│   ├── healthy_instances_test.json
│   ├── brown_blight_instances_*.json
│   ├── red_spot_instances_*.json
│   ├── gray_blight_instances_*.json
│   ├── algal_spot_instances_*.json
│   ├── helopeltis_instances_*.json
│   └── combined_instances_*.json
├── scripts/
│   ├── reorganize_dataset.py    # Dataset reorganization script
│   ├── convert_to_coco.py       # COCO conversion script
│   └── fix_structure.py         # Structure fixing script
├── LICENSE
├── README.md
└── requirements.txt
```

- Splits: Each category has its own `sets/` directory (e.g., `tea_leaves/healthy/sets/train.txt`). Split files list image stems (format: `{image_name}` without extension). If missing, all images in that category are used.

## Sample images

Below are example images for each category in this dataset. Paths are relative to this README location.

<table>
  <tr>
    <th>Category</th>
    <th>Sample</th>
  </tr>
  <tr>
    <td><strong>Healthy</strong></td>
    <td>
      <img src="tea_leaves/healthy/images/20211231_174942.jpg" alt="Healthy example" width="260"/>
      <div align="center"><code>tea_leaves/healthy/images/20211231_174942.jpg</code></div>
    </td>
  </tr>
  <tr>
    <td><strong>Brown Blight</strong></td>
    <td>
      <img src="tea_leaves/brown_blight/images/20211205_153733.jpg" alt="Brown blight example" width="260"/>
      <div align="center"><code>tea_leaves/brown_blight/images/20211205_153733.jpg</code></div>
    </td>
  </tr>
  <tr>
    <td><strong>Red Spot</strong></td>
    <td>
      <img src="tea_leaves/red_spot/images/20211205_154648.jpg" alt="Red spot example" width="260"/>
      <div align="center"><code>tea_leaves/red_spot/images/20211205_154648.jpg</code></div>
    </td>
  </tr>
  <tr>
    <td><strong>Gray Blight</strong></td>
    <td>
      <img src="tea_leaves/gray_blight/images/20211225_233634.jpg" alt="Gray blight example" width="260"/>
      <div align="center"><code>tea_leaves/gray_blight/images/20211225_233634.jpg</code></div>
    </td>
  </tr>
  <tr>
    <td><strong>Algal Spot</strong></td>
    <td>
      <img src="tea_leaves/algal_spot/images/20211226_100944.jpg" alt="Algal spot example" width="260"/>
      <div align="center"><code>tea_leaves/algal_spot/images/20211226_100944.jpg</code></div>
    </td>
  </tr>
  <tr>
    <td><strong>Helopeltis</strong></td>
    <td>
      <img src="tea_leaves/helopeltis/images/20211205_155223.jpg" alt="Helopeltis example" width="260"/>
      <div align="center"><code>tea_leaves/helopeltis/images/20211205_155223.jpg</code></div>
    </td>
  </tr>
</table>

## Annotation schema

- CSV per-image schemas (stored under each category's `csv/` folder):
  - Classification task: columns include `item, x, y, width, height, label` (full-image bounding box: `[0, 0, image_width, image_height]`).
- COCO-style (generated):
```json
{
  "info": {"year": 2025, "version": "1.0", "description": "Tea Leaf Disease Classification healthy train split", "url": ""},
  "images": [{"id": 1, "file_name": "tea_leaves/healthy/images/20211231_174942.jpg", "width": 256, "height": 256}],
  "categories": [
    {"id": 0, "name": "background", "supercategory": "background"},
    {"id": 1, "name": "healthy", "supercategory": "tea_leaf"},
    {"id": 2, "name": "brown_blight", "supercategory": "tea_leaf"},
    {"id": 3, "name": "red_spot", "supercategory": "tea_leaf"},
    {"id": 4, "name": "gray_blight", "supercategory": "tea_leaf"},
    {"id": 5, "name": "algal_spot", "supercategory": "tea_leaf"},
    {"id": 6, "name": "helopeltis", "supercategory": "tea_leaf"}
  ],
  "annotations": [{"id": 1, "image_id": 1, "category_id": 1, "bbox": [0, 0, 256, 256], "area": 65536, "iscrowd": 0}]
}
```

- Label maps: `tea_leaves/labelmap.json` defines the category mapping; the provided converter normalizes to 6 categories (healthy=1, brown_blight=2, red_spot=3, gray_blight=4, algal_spot=5, helopeltis=6).

## Stats and splits

- Total labeled images: 5,867
  - Healthy: 1,000 images
  - Brown Blight: 867 images
  - Red Spot: 1,000 images
  - Gray Blight: 1,000 images
  - Algal Spot: 1,000 images
  - Helopeltis: 1,000 images
- Training set: 4,106 images (4,106 annotations) (distributed across category-specific `sets/train.txt` files)
- Validation set: 880 images (880 annotations) (distributed across category-specific `sets/val.txt` files)
- Test set: 881 images (881 annotations) (distributed across category-specific `sets/test.txt` files)
- Classes: 6 (healthy=1, brown_blight=2, red_spot=3, gray_blight=4, algal_spot=5, helopeltis=6)
- Splits provided via `tea_leaves/{category}/sets/*.txt` for each category. You may define your own splits by editing those files.

## Quick start

Python (COCO):
```python
from pycocotools.coco import COCO
coco = COCO("annotations/healthy_instances_train.json")
img_ids = coco.getImgIds()
img = coco.loadImgs(img_ids[0])[0]
ann_ids = coco.getAnnIds(imgIds=img['id'])
anns = coco.loadAnns(ann_ids)
```

Convert CSV to COCO JSON:
```bash
python scripts/convert_to_coco.py --root . --out annotations --categories healthy brown_blight red_spot gray_blight algal_spot helopeltis --splits train val test --combined
```

Dependencies:
```bash
python -m pip install pillow
```

Optional for the COCO API example:
```bash
python -m pip install pycocotools
```

## Evaluation and baselines

- Metric: Accuracy for classification; report F1 for historical comparison if desired.
- Reference results: Baseline results to be added.

## Datasheet (data card)

- Motivation: Tea leaf disease classification to help farmers quickly identify plant diseases to prevent crop loss and ensure food security.
- Composition: RGB images of tea leaves; 6 classes (healthy, brown_blight, red_spot, gray_blight, algal_spot, helopeltis).
- Collection process: Field images of tea leaves collected for disease research.
- Preprocessing: Images resized to 256×256 pixels; COCO JSON produced by script.
- Distribution: Data hosted in this repository; standardized structure and conversion scripts provided.
- Maintenance: Community contributions via issue tracker.

## Known issues and caveats

- Classification task: This is a classification dataset. Each image has a full-image bounding box annotation indicating its class.
- Dataset balance: The dataset is relatively balanced, with most categories having around 1,000 images (brown_blight has 867 images).
- Coordinates are in pixel units with origin at the image top-left. Ensure downstream tooling expects absolute COCO boxes.
- Image resolution: All images are standardized to 256×256 pixels.

## License

This dataset is licensed under the Creative Commons Attribution 4.0 International License (CC BY 4.0). Check the original dataset terms and cite appropriately.

See `LICENSE` for the full license text.

## Citation

If you use this dataset, please cite:

```
[Citation information to be added]
```

## Changelog

- **V1.0.0** (2025): Initial standardized structure and COCO conversion utility

## Contact

- Maintainers: [To be added]
- Original authors: [To be added]
- Source: [To be added]
