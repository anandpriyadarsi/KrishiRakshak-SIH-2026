# Uploaded source-file audit

The uploaded files were treated as design and feature inputs. They are not copied into the final repository because keeping multiple runnable variants would make the GitHub project ambiguous.

| Uploaded file | Finding | Final decision |
| --- | --- | --- |
| `AI-Crop Disease.py` | Single-file HTTP app with optional Hugging Face classifier and embedded UI | Real model idea retained; code split into modules |
| `AI-Crop Disease (2).py` | Byte-for-byte duplicate of `AI-Crop Disease.py` | Removed as duplicate |
| `app.py` | Single-file app using filename keywords as “analysis” | Filename inference removed completely |
| `KrishiRakshak — single-file Python.txt` | Earlier minimal filename-based prototype | Superseded by the modular app |
| `index.html` | Attractive standalone mock, but result depends on filename and a timer | Visual direction retained; mock logic replaced with API integration |
| `Mahiro.txt` | Large Tkinter prototype with useful crop/advisory data and model integration | Useful crop/advisory concepts retained; desktop duplication not retained |

## Major corrections

1. **No silent fake inference.** Demo output is presenter-selected and visibly marked as simulated.
2. **No impossible sensor claims.** Leaf colour is not used to infer soil pH, soil moisture, air temperature, or humidity.
3. **Real weather context.** Weather comes from Open-Meteo when requested; otherwise its status is skipped/unavailable.
4. **No fake SMS success.** The UI does not claim alerts are enabled when no provider exists.
5. **No insecure identity-by-phone flow.** Device-local history uses a random client identifier; no mobile number is collected.
6. **No embedded 40–60 kB frontend string.** HTML, CSS, JavaScript, and Python are independently maintainable.
7. **Safer uploads.** Request size, actual image format, dimensions, and decompression limits are validated.
8. **Honest yield scope.** The output is a yield-protection priority, not an untrained numerical yield prediction.

## Retained strengths

- KrishiRakshak product identity and visual direction.
- Mobile-first upload, crop selection, location context, advisories, and history.
- PlantVillage MobileNetV2 integration as an optional prototype classifier.
- Supported crop list and conservative action guidance.
- Multi-language interface structure.
- Offline-friendly demo flow for SIH presentation reliability.
