# Dice Probability Calculator

An offline desktop calculator for exact tabletop dice probabilities. Release candidate (M5); no published release yet.

## Windows quick start

Once a Windows build is available, extract its ZIP and double-click `DiceProbabilityCalculator.exe`. No Python installation is needed for that build. The executable is unsigned; verify its source before running it.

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
.\.venv\Scripts\python.exe -m PyInstaller --noconfirm --clean --onefile --windowed --name DiceProbabilityCalculator app.py
```

The executable is in `dist/`. PyInstaller is a build-only dependency. Test the executable on Windows before distributing it.

## GitHub release procedure

Create a repository and upload the project contents (including hidden `.github` and `.gitignore`). Run the Tests and Windows release build workflows. Download the Windows ZIP from the successful workflow's artifacts, verify it on Windows, then create a GitHub release and attach that ZIP. Tag pushes also trigger the build; the workflow does not automatically publish releases.

## License

MIT; see LICENSE.
