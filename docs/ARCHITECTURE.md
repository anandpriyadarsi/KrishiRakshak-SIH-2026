# Architecture

KrishiRakshak separates evidence sources so the UI cannot accidentally present a fallback as real AI.

```mermaid
flowchart TD
    UI[Mobile web interface] --> API[Flask analysis API]
    API --> IMG[Image validation and quality]
    API --> CLS[Real model or labelled demo]
    API --> WX[Live Open-Meteo context]
    API --> SOIL[Optional measured soil input]
    IMG --> FUSION[Explainable risk fusion]
    CLS --> FUSION
    WX --> FUSION
    SOIL --> FUSION
    FUSION --> RESULT[Advisory and follow-up priority]
    RESULT --> HISTORY[Compact anonymous history]
```

## Trust boundaries

| Component | Evidence it may claim | Evidence it may not claim |
| --- | --- | --- |
| Image quality | dimensions, brightness, contrast, edge strength | disease identity |
| Real classifier | ranked PlantVillage model classes | expert confirmation or calibrated field accuracy |
| Demo classifier | presenter-selected scenario | any inference from pixels |
| Weather client | returned Open-Meteo values | sensor observations at the exact farm |
| Soil input | value entered from a test/sensor | value inferred from a leaf photo |
| Risk fusion | transparent follow-up score and factors | probability of disease or tonnes-per-hectare loss |

## Request flow

1. Flask caps request size before application processing.
2. Pillow validates image bytes and format; the filename is sanitised and the image is not written to disk.
3. The image-quality module produces observable capture warnings.
4. The classifier executes the configured real/demo path and labels its source in the response.
5. Weather is fetched only when requested. Failures remain `unavailable`; no fallback weather is invented.
6. Optional soil values are range-validated and marked as user/sensor inputs.
7. Risk fusion lists every material factor and its score impact.
8. The API returns the full result, while SQLite stores only a compact history summary.

## Production work still required

- Move from Flask’s development server to a production WSGI server and HTTPS reverse proxy.
- Add authentication/authorisation if histories must sync between devices.
- Establish retention, consent, deletion, and audit policies before collecting farmer data.
- Pin and scan dependencies, review the model licence, and create a model/data card.
- Add rate limiting, observability, backups, and incident handling.
- Validate advice with agricultural experts and local regulatory guidance.
