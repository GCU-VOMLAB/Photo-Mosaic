<h1 align="center">Photo Mosaic Framework</h1>

<p align="center">
  <b>RGB-Based Photo Matching and Automated Scene Construction in Blender</b>
</p>

<p align="center">
  <a href="#overview">Overview</a> &nbsp;·&nbsp;
  <a href="#requirements">Requirements</a> &nbsp;·&nbsp;
  <a href="#project-structure">Project Structure</a> &nbsp;·&nbsp;
  <a href="#installation">Installation</a> &nbsp;·&nbsp;
  <a href="#usage">Usage</a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.8%2B-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python 3.8+">
  <img src="https://img.shields.io/badge/Blender-4.0%2B-E87D0D?style=flat-square&logo=blender&logoColor=white" alt="Blender 4.0+">
  <img src="https://img.shields.io/badge/OpenCV-4.5%2B-555555?style=flat-square&logo=opencv&logoColor=white" alt="OpenCV 4.5+">
</p>

<!--
RESULT IMAGES
After uploading the README to GitHub, attach three images directly in the editor.
Replace the three placeholder URLs with the generated attachment URLs, then
remove the opening and closing comment markers around this block.
Use only images approved for public release.

<p align="center">
  <img src="TARGET_IMAGE_URL" alt="Target image" width="30%">
  <img src="MOSAIC_IMAGE_URL" alt="Photo mosaic" width="30%">
  <img src="DETAIL_IMAGE_URL" alt="Individual photo tiles" width="30%">
</p>
<p align="center">
  <sub>Target Image &nbsp;·&nbsp; Photomosaic &nbsp;·&nbsp; Tile-level Detail</sub>
</p>
-->

<!--
CONCEPT VISUALIZATION
Attach the concept illustration directly in the GitHub README editor.
Replace CONCEPT_IMAGE_URL with its attachment URL, then remove the
opening and closing comment markers around this block.

<p align="center">
  <img src="CONCEPT_IMAGE_URL" alt="Illustrative overview of the photo mosaic workflow" width="100%">
</p>
<p align="center">
  <sub>Concept visualization of the photo mosaic workflow, from source photographs and color matching to mosaic construction. AI-generated illustration; not a direct output of the code.</sub>
</p>
-->

---

## Overview

**Photo Mosaic Framework** is an automated pipeline for constructing photo-based visual compositions in Blender. It combines RGB-based image matching, mosaic layout generation, and procedural scene construction to transform collections of photographs into editable scenes composed of individual photo tiles.

The framework supports priority photo placement, emissive materials, and dedicated highlights for event photographs, providing a flexible foundation for large-scale visual content creation.

### Image Dataset

The project uses a Jeju-themed image collection featuring natural landscapes, cultural sites, and local scenery as source photographs. Additional event photographs can be supplied for priority placement.

<!--
DATASET SAMPLES (optional)
Replace each placeholder with a GitHub attachment URL and uncomment this block.
Use only publicly shareable sample photographs.

<p align="center">
  <img src="DATASET_IMAGE_01_URL" alt="Dataset sample 1" width="18%">
  <img src="DATASET_IMAGE_02_URL" alt="Dataset sample 2" width="18%">
  <img src="DATASET_IMAGE_03_URL" alt="Dataset sample 3" width="18%">
  <img src="DATASET_IMAGE_04_URL" alt="Dataset sample 4" width="18%">
  <img src="DATASET_IMAGE_05_URL" alt="Dataset sample 5" width="18%">
</p>
<p align="center">
  <sub>Selected photographs from the Jeju image collection.</sub>
</p>
-->

The original image dataset, target images, and Blender scene files are not included in this repository.

## Requirements

| Component | Requirement |
| :--- | :--- |
| Python | 3.8 or later |
| Blender | 4.0 or later |
| Dependencies | OpenCV, NumPy, psutil |

## Project Structure

```text
photo-mosaic-blender/
├── mosaic_generator/        # Photo matching and layout generation
├── blender_mosaic/          # Blender scene construction
├── generate_mosaic.py       # Mosaic layout entry point
├── build_blender_scene.py   # Blender scene entry point
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

```bash
git clone https://github.com/YOUR_USERNAME/photo-mosaic-blender.git
cd photo-mosaic-blender
pip install -r requirements.txt
```

Scene construction runs in Blender's built-in Python environment.

## Usage

### 1. Prepare the Input Data

Save a Blender scene in the project directory and organize the input files as follows:

```text
photo-mosaic-blender/
├── scene.blend
├── character/
│   └── chunga-resize.png    # Target image (PNG with alpha channel)
├── select_data/             # Event photographs
├── data/                    # Background photographs
└── select_person.txt        # Priority photo filenames (optional)
```

Source photographs can be provided in JPG, JPEG, or PNG format. To prioritize specific event photographs, list their filenames in `select_person.txt`, one per line.

### 2. Generate the Mosaic Layout

Run the following command from the project directory:

```bash
python generate_mosaic.py --target_image ./character/chunga-resize.png --event select_data --background data
```

The generated mosaic layout is saved as `mosaic_data.json`.

### 3. Construct the Blender Scene

Open `scene.blend` in Blender, navigate to the **Scripting** workspace, open `build_blender_scene.py`, and select **Run Script**.

Alternatively, run the script from the command line:

```bash
blender scene.blend --python build_blender_scene.py
```

The script constructs an editable Blender scene with individual textured photo planes, emissive materials, and event-photo highlights.

> Run layout generation from the directory containing the Blender scene. Keep `mosaic_data.json` and the source photo folders in that directory so Blender can resolve the relative image paths. Save the scene after construction.

## Acknowledgments

본 연구는 과학기술정보통신부 및 정보통신기획평가원의 생성AI선도인재양성사업 (IITP-2026-RS-2026-25545512) 및 정부(과학기술정보통신부)의 재원으로 한국연구재단의 지원(RS-2025-00554526)을 받아 수행된 연구임.
