# Dice Probability Calculator

An offline desktop calculator for exact tabletop dice probabilities.

## Windows quick start

Download the Windows ZIP and SHA256SUMS.txt from the [Releases page](https://github.com/Deosaa/dice-probability-calculator/releases) when available. Compare the ZIP hash using `Get-FileHash .\DiceProbabilityCalculator-Windows.zip -Algorithm SHA256`. Extract the ZIP and open `DiceProbabilityCalculator.exe` inside the application folder. Keep the entire folder together. No Python installation is needed. The executable is unsigned. A matching checksum verifies integrity, not safety. If security software blocks the download, do not bypass it; use the source option below and report the detection.

## Run from source

Install Python 3.12 with Tcl/Tk, open PowerShell in the project directory and run `python app.py`. If Python is not on PATH, use its full executable path. No pip packages are required to run from source.

Enter notation such as `2d6+3`, an integer target, and a comparison (`>=`, `>`, `<=`, `<`, `==`, `!=`). Click Calculate to see the probability, mean, range and distribution. Roll dice generates a random result independently.

Supports 1–100 fair dice of one size (D4, D6, D8, D10, D12, D20, D100), with an optional integer modifier. Probabilities are exact internally; percentages are rounded, large charts group adjacent outcomes, and very long fractions may be omitted from display. Mixed pools and rerolls are not supported.

## Tests

`python -m unittest discover -v`

On headless Linux with Xvfb and Tk installed: `xvfb-run -a python -m unittest discover -v`.

## Build on Windows

From PowerShell in the project directory:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-build.txt
.\.venv\Scripts\python.exe -m PyInstaller --noconfirm --clean --onedir --noupx --windowed --name DiceProbabilityCalculator app.py
```

The complete application folder is in `dist/DiceProbabilityCalculator/`. PyInstaller is a build-only dependency. Test the executable on Windows before distributing it.

## GitHub release procedure

Create a repository and upload the project contents (including hidden `.github` and `.gitignore`). Run the Tests and Windows release build workflows. Download the Windows ZIP from the successful workflow's artifacts, verify it on Windows, then create a GitHub release and attach that ZIP and SHA256SUMS.txt. Tag pushes also trigger the build; the workflow does not automatically publish releases.

## License

MIT; see LICENSE.
