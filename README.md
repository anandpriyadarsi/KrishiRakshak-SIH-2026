# KrishiRakshak

KrishiRakshak is a responsible SIH research prototype for crop-image screening and field early warning. It combines:

- an optional PlantVillage crop-disease image classifier;
- live current weather and a three-day forecast from Open-Meteo;
- optional **measured** soil pH and moisture; and
- transparent rules that rank how urgently a farmer should verify the field.

The repository deliberately separates a usable demo from real inference. It never presents filename matching, random output, or photo-derived soil/weather estimates as AI evidence.

## What works

- Mobile-friendly crop photo upload with image type, size, and quality checks.
- Two inference paths:
  - `demo` (default): a clearly labelled, presenter-controlled simulation.
  - `real`: the optional Hugging Face image-classification model.
- `auto` mode: attempts real inference and falls back to a prominently labelled simulation if the model cannot load.
- Fourteen PlantVillage crop types and 38 model classes.
- Real geocoding/current weather/three-day forecast when the user requests it.
- Optional sensor or soil-test inputs; soil values are never guessed from a photograph.
- Explainable disease + weather + soil early-warning factors.
- Conservative, reviewable next-action advice.
- Anonymous device-scoped history. Uploaded images, coordinates, weather payloads, and soil measurements are not stored.
- English, Hindi, Marathi, Tamil, Telugu, and Bengali interface text. Agronomic result text remains English in this version.
- Standard-library unit tests and a GitHub Actions workflow.

## Quick start (demo mode)

Python 3.10 or newer is recommended.

### Windows PowerShell

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
$env:KRISHI_MODEL_MODE="demo"
python app.py
```

### macOS or Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
export KRISHI_MODEL_MODE=demo
python app.py
```

Open `http://127.0.0.1:8000`.

Demo mode still checks the uploaded file and photo quality, and it can use live weather and measured soil inputs. The selected disease scenario is simulated and visibly marked as simulated.

## Enable real image inference

The first real run can be much slower because PyTorch, Transformers, and model weights must be installed/downloaded.

```bash
python -m pip install -r requirements-ml.txt
```

Then set real mode and start the app:

```bash
# macOS/Linux
export KRISHI_MODEL_MODE=real
python app.py
```

```powershell
# Windows PowerShell
$env:KRISHI_MODEL_MODE="real"
python app.py
```

The configured model is [`linkanjarad/mobilenet_v2_1.0_224-plant-disease-identification`](https://huggingface.co/linkanjarad/mobilenet_v2_1.0_224-plant-disease-identification), a MobileNetV2 model fine-tuned on PlantVillage. Its model card reports 38 classes and 95.41% evaluation accuracy, but also states that it must not replace expert diagnosis. Real field photos can differ substantially from the clean training images.

## Run tests

```bash
python -m unittest discover -s tests -v
```

The test suite always uses demo classification and a stub weather client. It does not download the ML model or call an external API.

## Project structure

```text
KrishiRakshak/
├── app.py                         # Local development entry point
├── krishi_rakshak/
│   ├── __init__.py                # Flask app factory and API routes
│   ├── advisories.py              # Supported crops and reviewed advice
│   ├── config.py                  # Environment-based configuration
│   ├── database.py                # Minimal anonymous scan history
│   ├── image_quality.py           # Observable photo-quality checks
│   ├── model.py                   # Real/demo classifier boundary
│   ├── risk.py                    # Explainable signal-fusion rules
│   ├── service.py                 # Validation and analysis orchestration
│   └── weather.py                 # Open-Meteo integration
├── templates/index.html           # Accessible application shell
├── static/css/styles.css          # Responsive styling
├── static/js/app.js               # Frontend state and API integration
├── tests/                         # API and logic tests
├── docs/                          # Architecture and source-file audit
├── requirements.txt               # Lightweight web dependencies
└── requirements-ml.txt            # Optional real-inference dependencies
```

## Configuration

`.env.example` is a reference; this project intentionally does not load `.env` files automatically. Export/set the required values in your terminal or deployment platform.

| Variable | Default | Purpose |
| --- | --- | --- |
| `KRISHI_MODEL_MODE` | `demo` | `demo`, `auto`, or `real` |
| `KRISHI_MODEL_NAME` | PlantVillage MobileNetV2 model | Hugging Face model identifier |
| `KRISHI_HOST` | `127.0.0.1` | Development bind address |
| `KRISHI_PORT` | `8000` | Development port |
| `KRISHI_DEBUG` | `0` | Enable Flask debug mode only for local development |
| `KRISHI_MAX_IMAGE_MB` | `8` | Maximum request size |
| `KRISHI_WEATHER_TIMEOUT_SECONDS` | `5` | External weather timeout |
| `KRISHI_HISTORY_LIMIT` | `20` | Results returned to one device |
| `KRISHI_DATABASE` | `instance/krishi_rakshak.db` | SQLite path |

## API summary

| Method | Endpoint | Purpose |
| --- | --- | --- |
| `GET` | `/api/health` | Service and model-mode status |
| `GET` | `/api/crops` | Supported crops and demo scenarios |
| `POST` | `/api/analyse` | Multipart image + optional context analysis |
| `GET` | `/api/history` | Recent compact results for `X-Client-ID` |

`/api/analyse` expects `multipart/form-data` with an `image` field. Optional fields are `crop`, `demo_scenario`, `location`, `latitude`, `longitude`, `weather_enabled`, `soil_ph`, and `soil_moisture`.

## Responsible prototype boundaries

This version does **not** claim to provide:

- laboratory-confirmed disease diagnosis;
- reliable performance on every Indian crop or real field background;
- sensor-free soil pH or soil moisture measurement;
- working SMS/WhatsApp delivery;
- production authentication or multi-farm account management;
- calibrated probability of outbreak or yield loss; or
- tonnes-per-hectare yield prediction.

The “potential yield-loss pressure” output is only a follow-up priority derived from the early-warning score. A real yield model needs crop stage, acreage, variety, management, historical harvests, and validated local training data.

## Weather and data notes

Live weather uses [Open-Meteo](https://open-meteo.com/) geocoding and forecast APIs. The app sends a location or coordinates only when live weather is enabled. Check Open-Meteo’s current licence/attribution requirements before a public or commercial deployment.

The local SQLite history stores a hash of a browser-generated identifier and a compact result summary. It does not store the uploaded image, raw coordinates, full weather response, or soil inputs. This is still a prototype privacy design, not a formal security audit.

## Upload this folder to GitHub

From inside the `KrishiRakshak` folder:

```bash
git init
git add .
git commit -m "Build responsible KrishiRakshak SIH prototype"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
git push -u origin main
```

Before pushing, run the tests and verify `git status`. Do not commit the `instance/` database, virtual environment, model cache, API credentials, or farmer data; the supplied `.gitignore` excludes common local files.

## Next technically meaningful milestones

1. Collect and label representative Indian field images with agronomist review.
2. Measure per-class precision, recall, confusion matrix, and calibration on a held-out field test set.
3. Add an “unknown/out-of-distribution” rejection path instead of forcing every image into a PlantVillage class.
4. Replace generic fusion rules with validated crop-stage and region-specific disease-risk models.
5. Connect a real soil/sensor ingestion interface and a consented alert provider.
6. Build a separate yield model only after historical crop, weather, management, and harvest data are available.

No software licence is included yet. The SIH team should agree on ownership and choose a licence before making the repository public.
