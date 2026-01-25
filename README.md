# Tea Leaf Disease Classification

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-green?logo=creativecommons&logoColor=white)](https://creativecommons.org/licenses/by/4.0/)
[![Version](https://img.shields.io/badge/version-1.0.0-blue?logo=semver&logoColor=white)](https://github.com/ai-agriculture-circuits-and-systems/tea_leaf_disease_classification)
[![GitHub stars](https://img.shields.io/github/stars/ai-agriculture-circuits-and-systems/tea_leaf_disease_classification?style=flat&logo=github&label=Stars&color=orange&labelColor=orange&logoColor=white)](https://github.com/ai-agriculture-circuits-and-systems/tea_leaf_disease_classification)
[![GitHub forks](https://img.shields.io/github/forks/ai-agriculture-circuits-and-systems/tea_leaf_disease_classification?style=flat&logo=github&label=Forks&color=yellow&labelColor=yellow&logoColor=white)](https://github.com/ai-agriculture-circuits-and-systems/tea_leaf_disease_classification)
[![GitHub watchers](https://img.shields.io/github/watchers/ai-agriculture-circuits-and-systems/tea_leaf_disease_classification?style=flat&logo=github&label=Watchers&color=cyan&labelColor=cyan&logoColor=white)](https://github.com/ai-agriculture-circuits-and-systems/tea_leaf_disease_classification)
[![GitHub issues](https://img.shields.io/github/issues/ai-agriculture-circuits-and-systems/tea_leaf_disease_classification?style=flat&logo=github&label=Issues&color=red&labelColor=red&logoColor=white)](https://github.com/ai-agriculture-circuits-and-systems/tea_leaf_disease_classification/issues)
[![GitHub pull requests](https://img.shields.io/github/issues-pr/ai-agriculture-circuits-and-systems/tea_leaf_disease_classification?style=flat&logo=github&label=PRs&color=lime&labelColor=lime&logoColor=white)](https://github.com/ai-agriculture-circuits-and-systems/tea_leaf_disease_classification/pulls)
[![GitHub contributors](https://img.shields.io/github/contributors/ai-agriculture-circuits-and-systems/tea_leaf_disease_classification?style=flat&logo=github&label=Contributors&color=purple&labelColor=purple&logoColor=white)](https://github.com/ai-agriculture-circuits-and-systems/tea_leaf_disease_classification/graphs/contributors)
[![GitHub last commit](https://img.shields.io/github/last-commit/ai-agriculture-circuits-and-systems/tea_leaf_disease_classification?style=flat&logo=github&label=Last%20Commit&color=gray&labelColor=gray&logoColor=white)](https://github.com/ai-agriculture-circuits-and-systems/tea_leaf_disease_classification/commits)
[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.xxxxx-indigo?logo=doi&logoColor=white)](https://doi.org/10.5281/zenodo.xxxxx)

Tea leaf disease classification dataset for computer vision and deep learning research in agricultural applications. This dataset contains high-resolution images of tea leaves, including healthy samples and various disease conditions, annotated for classification tasks.

- **Project page**: TBD
- **Original paper**: TBD
- **Dataset repository**: `https://github.com/ai-agriculture-circuits-and-systems/tea_leaf_disease_classification`

## TL;DR

- **Task**: Classification
- **Modality**: RGB
- **Platform**: Ground
- **Real/Synthetic**: Real
- **Images**: 5,867 labeled images
- **Classes**: 6 disease/health categories
  - **Healthy**: 1,000 images
  - **Brown Blight**: 867 images
  - **Red Spot**: 1,000 images
  - **Gray Blight**: 1,000 images
  - **Algal Spot**: 1,000 images
  - **Helopeltis**: 1,000 images
- **Resolution**: 256×256 pixels
- **Annotations**: COCO JSON (image-level via full-image boxes)
- **Total annotations**: 5,867 (one per image for classification)
- **License**: CC BY 4.0 (see LICENSE)
- **Citation**: See below

## Table of Contents

- [Download](#download)
- [Dataset Structure](#dataset-structure)
- [Sample Images](#sample-images)
- [Annotation Schema](#annotation-schema)
- [Stats and Splits](#stats-and-splits)
- [Quick Start](#quick-start)
- [Evaluation and Baselines](#evaluation-and-baselines)
- [Datasheet (Data Card)](#datasheet-data-card)
- [Known Issues and Caveats](#known-issues-and-caveats)
- [License](#license)
- [Citation](#citation)
- [Changelog](#changelog)
- [Contact](#contact)

## Download

- **Original dataset**: TBD
- **This repository**: Hosts structure and conversion scripts only; place the downloaded folders under this directory.
- **Local license file**: See `LICENSE` (CC BY 4.0).

## Dataset Structure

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

## Sample Images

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

## Annotation Schema

- **CSV format** (stored under `tea_leaves/{category}/csv/{image_name}.csv`):
  - Format: `item, x, y, width, height, label`
  - Classification task: full-image bounding box `[0, 0, image_width, image_height]`
  - Coordinates use the top-left corner as origin (0, 0)
  - Units are in pixels

- **COCO format** (generated):
  - Generated using the provided conversion script
  - Follows standard COCO annotation format with images, annotations, and categories
  - Bounding boxes in `[x, y, width, height]` format

- **Label maps**: `tea_leaves/labelmap.json` defines the category mapping (healthy=1, brown_blight=2, red_spot=3, gray_blight=4, algal_spot=5, helopeltis=6)

## Stats and Splits

### Image counts by category

| Category | Train | Val | Test | Total |
|----------|-------|-----|------|-------|
| Healthy | ~700 | ~150 | ~150 | 1,000 |
| Brown Blight | ~607 | ~130 | ~130 | 867 |
| Red Spot | ~700 | ~150 | ~150 | 1,000 |
| Gray Blight | ~700 | ~150 | ~150 | 1,000 |
| Algal Spot | ~700 | ~150 | ~150 | 1,000 |
| Helopeltis | ~700 | ~150 | ~150 | 1,000 |
| **Total** | **4,107** | **880** | **880** | **5,867** |

Splits provided via `tea_leaves/{category}/sets/*.txt` for each category. You may define your own splits by editing those files.

## Quick Start

### Using COCO API

```python
from pycocotools.coco import COCO
import json

# Load COCO annotations
coco = COCO('annotations/healthy_instances_train.json')

# Get all image IDs
img_ids = coco.getImgIds()
print(f"Total images: {len(img_ids)}")

# Get all category IDs
cat_ids = coco.getCatIds()
categories = [coco.loadCats([id])[0]['name'] for id in cat_ids]
print(f"Categories: {categories}")

# Load a specific image and its annotations
img_id = img_ids[0]
img_info = coco.loadImgs([img_id])[0]
ann_ids = coco.getAnnIds(imgIds=[img_id])
anns = coco.loadAnns(ann_ids)

print(f"Image: {img_info['file_name']}")
print(f"Size: {img_info['width']}x{img_info['height']}")
print(f"Annotations: {len(anns)}")
```

### Converting to COCO format

If you need to regenerate COCO annotations from CSV files:

```bash
python scripts/convert_to_coco.py --root . --out annotations --categories healthy brown_blight red_spot gray_blight algal_spot helopeltis --splits train val test --combined
```

### Dependencies

**Required**:
- `Pillow>=9.5` (for image processing)

**Optional**:
- `pycocotools>=2.0.7` (for COCO API)

Install with:
```bash
pip install -r requirements.txt
```

## Evaluation and Baselines

- **Primary metric**: 
  - Classification: Accuracy, Precision, Recall, F1-score (per class and macro-averaged)
- **Baseline results**: TBD

## Datasheet (Data Card)

### Motivation

Tea leaf disease classification to help farmers quickly identify plant diseases to prevent crop loss and ensure food security.

### Composition

The dataset consists of:
- **Image types**: RGB images of tea leaves
- **Categories**: 6 classes (healthy, brown_blight, red_spot, gray_blight, algal_spot, helopeltis)
- **Annotation format**: Per-image CSV files with full-image bounding boxes for classification

### Collection Process

- **Source**: Field images of tea leaves collected for disease research
- **Annotation tool**: Manual annotation of disease category
- **Validation**: Images verified for correct disease category

### Preprocessing

- Images resized to 256×256 pixels
- COCO JSON annotations produced by conversion script
- Annotations provided in CSV format and converted to COCO format using the provided conversion script

### Distribution

- Dataset is distributed under CC BY 4.0 license
- Data hosted in this repository with standardized structure and conversion scripts

### Maintenance

- Dataset structure has been standardized according to the dataset structure specification
- COCO format annotations are generated from CSV files using the provided conversion script

## Known Issues and Caveats

1. **Full-Image Annotations**: This is a classification dataset. Each image has a full-image bounding box annotation indicating its class (not instance-level detection).
2. **Dataset Balance**: The dataset is relatively balanced, with most categories having around 1,000 images (brown_blight has 867 images).
3. **Coordinate System**: Coordinates are in pixel units with origin at the image top-left. Ensure downstream tooling expects absolute COCO boxes.
4. **Fixed Resolution**: All images are standardized to 256×256 pixels.

## License

This dataset is licensed under the Creative Commons Attribution 4.0 International License (CC BY 4.0).

Check the original dataset terms and cite appropriately.

See `LICENSE` file for full license text.

## Citation

If you use this dataset, please cite:

```bibtex
@dataset{tea_leaf_disease_classification_2025,
  title={Tea Leaf Disease Classification Dataset},
  author={Dataset Contributors},
  year={2025},
  license={CC BY 4.0}
}
```

## Changelog

- **V1.0.0** (2025): Initial standardized structure and COCO conversion utility

## Contact

- **Maintainers**: Open to contributions via issue tracker
- **Original authors**: TBD
- **Source**: TBD
