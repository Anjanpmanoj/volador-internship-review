# Independent Inference Exercise

This guide documents the existing cup, book and bottle demonstration using the exported tabletop ONNX model. It processes static images locally and is separate from the WarCase application.

## Setup (Windows PowerShell)

From the repository root:

```powershell
cd inference_engine
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install onnxruntime numpy pillow
```

Python 3.11, ONNX Runtime 1.32.0, NumPy 2.4.6 and Pillow 13.0.0 were recorded in the previous successful run. Ultralytics was used in the Colab training experiment, but is not required by this independent ONNX inference script.

## Files and execution

The original independent example consists of `detector_demo.py`, `tabletop_detector.onnx`, `classes.txt` and the `samples/` directory. Keep those files together. The existing script uses `samples/` and `outputs/`, not `input/` and `output/`; no source changes are required if the original names are retained. These assets are separate from this documentation package.

With the independent assets present in the current directory, place an everyday-object JPG, JPEG or PNG in `samples/` and run:

```powershell
python detector_demo.py
explorer.exe .\outputs
```

The script writes annotated JPEGs in `outputs/` and execution logs and test-result JSON in `../results/`. Its recorded run loaded the model, processed six images and passed all eight software checks. False positives were observed; the software checks do not measure detection accuracy.

## Notes

Use sample photographs you own or have permission to share. The instructions are for the original independent tabletop model only; other project-specific weights and scripts are not included or supported by this guide.
