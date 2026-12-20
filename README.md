# Forge3D Browser Generator

## Overview

Forge3D Browser Generator is a local FastAPI + Three.js application that takes
structured user input and turns it into an interactive 3D model directly in the browser.

It supports:

- browser-based 3D preview
- rotate, zoom, and pan controls
- rule-based furniture and custom object generation
- periodic element atom visualization
- optional GLB export through Blender

## Project Structure

```text
.
|-- main.py
|-- models.py
|-- requirements.txt
|-- README.md
|-- services/
|   |-- __init__.py
|   `-- model_builder.py
|-- templates/
|   `-- index.html
|-- static/
|   |-- app.js
|   |-- style.css
|   `-- vendor/
|       |-- OrbitControls.js
|       `-- three.module.js
|-- blender_scripts/
|   `-- generated/
|-- exports/
`-- utils/
```

## Requirements

```txt
fastapi>=0.115.0,<1.0.0
uvicorn[standard]>=0.30.0,<1.0.0
pydantic>=2.8.0,<3.0.0
jinja2>=3.1.4,<4.0.0
python-multipart>=0.0.9,<1.0.0
```

## Main Files

### `main.py`

- serves the frontend at `GET /`
- exposes `GET /health`
- exposes `POST /generate-model-data`
- exposes optional `POST /generate-glb`
- serves downloadable model files

### `models.py`

Contains:

- validated request models
- structured scene response models
- viewer settings
- API error payloads

### `services/model_builder.py`

Builds browser-friendly scene JSON for:

- chair
- table
- cabinet
- lamp
- shelf
- custom objects
- periodic elements in atom mode

## Frontend

### `templates/index.html`

The frontend is a simple split layout:

- header with system health
- left configuration form
- right interactive 3D viewer
- model info summary card

### `static/style.css`

Provides:

- clean split-panel layout
- responsive form styling
- viewer layout and cards
- light professional interface

### `static/app.js`

Handles:

- form submission
- preset loading
- reset flow
- health check display
- Three.js scene setup
- OrbitControls
- rendering backend scene data
- optional GLB download

## How Rendering Works

1. The form collects object details.
2. JavaScript sends JSON to `POST /generate-model-data`.
3. FastAPI validates the input.
4. `ModelBuilderService` creates structured scene data.
5. `app.js` converts each component into Three.js meshes.
6. The viewer updates directly in the browser.

## Sample Request

```json
{
  "object_name": "Scandi Chair",
  "category": "chair",
  "shape": "box",
  "width": 1.0,
  "height": 1.4,
  "depth": 1.0,
  "material": "wood",
  "primary_color": "#c08a5b",
  "secondary_color": "#2e4a62",
  "style": "modern",
  "texture_type": "smooth",
  "features": ["legs", "backrest"],
  "level_of_detail": "medium"
}
```

## Sample Response

```json
{
  "status": "success",
  "scene": {
    "object_name": "Scandi Chair",
    "category": "chair",
    "resolved_shape": "box",
    "components": [
      {
        "id": "chair-seat",
        "label": "Seat"
      }
    ]
  }
}
```

## Run Locally

### 1. Open PowerShell in the project folder

```powershell
cd d:\coding\Portfolio
```

### 2. Create and activate a virtual environment

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
pip install -r requirements.txt
```

### 4. Start FastAPI on port 8001

```powershell
python -m uvicorn main:app --port 8001
```

### 5. Open the site

```text
http://127.0.0.1:8001/
```

### 6. Optional API docs

```text
http://127.0.0.1:8001/docs
```

## Quick Usage

- Click `Load Sample Chair` to preview a furniture model.
- Click `Load Sample Cabinet` for another preset.
- Change the form values and click `Generate Model`.
- Rotate with drag, zoom with scroll, and pan with `Shift + drag`.
- Use `Download GLB` if Blender export is available.

## Notes

- Blender is optional for browser preview.
- GLB export requires Blender to be installed and configured.
- Atom mode is educational and not a quantum simulation.

## Future Improvements

- richer material presets
- save and reload user sessions
- more product categories
- GLB / GLTF workflow improvements
- mobile-specific interaction tuning
