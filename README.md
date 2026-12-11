<h1 align="center">Photo Mosaic</h1>

<p align="center">
  <b>RGB-Based Photo Matching and Automated Scene Construction in Blender</b>
</p>

<br>

<p align="center">
  <a href="#overview">Overview</a> &nbsp;·&nbsp;
  <a href="#requirements">Requirements</a> &nbsp;·&nbsp;
  <a href="#project-structure">Project Structure</a> &nbsp;·&nbsp;
  <a href="#installation">Installation</a> &nbsp;·&nbsp;
  <a href="#usage">Usage</a> &nbsp;·&nbsp;
  <a href="#acknowledgments">Acknowledgments</a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.8%2B-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python 3.8+">
  <img src="https://img.shields.io/badge/Blender-4.0%2B-E87D0D?style=flat-square&logo=blender&logoColor=white" alt="Blender 4.0+">
  <img src="https://img.shields.io/badge/OpenCV-4.5%2B-555555?style=flat-square&logo=opencv&logoColor=white" alt="OpenCV 4.5+">
</p>

<br>

<table align="center">
  <tr>
    <td align="center" width="33%"><img src="assets/target.png" alt="Target character" width="100%"></td>
    <td align="center" width="33%"><img src="assets/mosaic.png" alt="Photomosaic example" width="100%"></td>
    <td align="center" width="33%"><img src="assets/detail.png" alt="AI-generated close-up illustration of photo tiles" width="100%"></td>
  </tr>
  <tr>
    <td align="center"><sub><b>Target Image</b></sub></td>
    <td align="center"><sub><b>Photomosaic</b></sub></td>
    <td align="center"><sub><b>Tile-level Detail (AI illustration)</b></sub></td>
  </tr>
</table>

<p align="center">
  <sub>The target and photomosaic are from existing project materials. The detail panel is an AI-generated illustration, not a crop or measured reconstruction of the mosaic.</sub>
</p>

<br>

<p align="center">
  <img src="assets/overview.png" alt="Illustrative overview of the photo mosaic workflow" width="100%">
</p>
<p align="center">
  <sub>AI-generated illustration of the photo mosaic workflow (not a direct output of the code).</sub>
</p>

<br>

---

## Overview

**Photo Mosaic** is an automated pipeline for constructing photo-based visual compositions in Blender. It combines RGB-based image matching, mosaic layout generation, and procedural scene construction to transform collections of photographs into editable scenes composed of individual photo tiles.

The framework supports priority photo placement, emissive materials, and dedicated highlights for event photographs, providing a flexible foundation for large-scale visual content creation.

<br>

### Image Dataset

The project uses a Jeju-themed image collection featuring natural landscapes, cultural sites, and local scenery as source photographs. Additional event photographs can be supplied for priority placement.

<p align="center">
  <img src="assets/dataset.png" alt="Selected photographs from the Jeju image collection" width="100%">
</p>
<p align="center">
  <sub>Selected photographs from the Jeju image collection.</sub>
</p>

The full-resolution source dataset, original input assets, and Blender scene files are not distributed with this repository. The `assets/` directory contains presentation images for this README only.

<br>

## Requirements

| Component | Requirement |
| :--- | :--- |
| Python | 3.8 or later |
| Blender | 4.0 or later |
| Dependencies | OpenCV, NumPy, psutil |

<br>

## Project Structure

```text
Photo-Mosaic/
├── assets/                  # README illustrations and previews
├── mosaic_generator/        # Photo matching and layout generation
├── blender_mosaic/          # Blender scene construction
├── generate_mosaic.py       # Mosaic layout entry point
├── build_blender_scene.py   # Blender scene entry point
├── requirements.txt
├── .gitignore
└── README.md
```

<br>

## Installation

```bash
git clone https://github.com/YOUR_USERNAME/Photo-Mosaic.git
cd Photo-Mosaic
pip install -r requirements.txt
```

Scene construction runs in Blender's built-in Python environment.

<br>

## Usage

### 1. Prepare the Input Data

Save a Blender scene in the project directory and organize the input files as follows:

```text
Photo-Mosaic/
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

<br>

## Acknowledgments

This work was supported by the Institute of Information & Communications Technology Planning & Evaluation (IITP) under the Leading Generative AI Human Resources Development (Grant No. IITP-2026-RS-2026-25545512) grant funded by the Korea government (MSIT).
