# \# Dice Probability Calculator

# 

# A lightweight, offline desktop application for calculating exact dice probabilities for tabletop wargames, RPGs, board games and game design.

# 

# \## Features

# 

# \- Supports D4, D6, D8, D10, D12, D20 and D100.

# \- Calculate pools of up to 100 dice.

# \- Standard dice notation, including `2d6+3`.

# \- Exact probability calculations rather than simulation estimates.

# \- Six target comparison operators.

# \- Expected value and outcome range.

# \- Probability distribution charts.

# \- Interactive dice rolling.

# \- No internet connection, account or telemetry required.

# 

# \## Download

# 

# Download the latest Windows build from the \[GitHub Releases page](https://github.com/Deosaa/dice-probability-calculator/releases).

# 

# 1\. Download the Windows ZIP.

# 2\. Extract the archive.

# 3\. Launch `DiceProbabilityCalculator.exe`.

# 

# No separate Python installation is required. The executable is unsigned.

# 

# \## Example calculations

# 

# | Dice | Target | Probability |

# |---|---|---:|

# | 1d6 | ≥ 4 | 50% |

# | 2d6 | ≥ 7 | 58.3333% |

# | 2d6+3 | ≥ 10 | 58.3333% |

# | 1d20 | = 20 | 5% |

# | 2d6 | = 12 | 2.7778% |

# 

# \## Run from source

# 

# Python 3.12 with Tcl/Tk is recommended.

# 

# ```bash

# python app.py

# ```

# 

# No third-party runtime dependencies are required.

# 

# \## Testing

# 

# ```bash

# python -m unittest discover -v

# ```

# 

# On headless Linux with Xvfb and Tk installed:

# 

# ```bash

# xvfb-run -a python -m unittest discover -v

# ```

# 

# \## Build on Windows

# 

# ```powershell

# python -m venv .venv

# .\\.venv\\Scripts\\python.exe -m pip install -r requirements-build.txt

# .\\.venv\\Scripts\\python.exe -m PyInstaller --noconfirm --clean --onefile --windowed --name DiceProbabilityCalculator app.py

# ```

# 

# The executable will be generated in the `dist/` directory. PyInstaller is a build-only dependency.

# 

# \## Current limitations

# 

# \- Only identical-sided dice within a single pool are supported.

# \- Mixed dice pools, rerolls and exploding dice are not currently supported.

# \- Displayed percentages are rounded.

# \- Large probability distributions group adjacent outcomes.

# \- Very long exact fractions may be omitted from the interface.

# 

# \## Roadmap

# 

# Potential future improvements include:

# 

# \- Mixed dice pools.

# \- Reroll mechanics.

# \- Exploding dice.

# \- Success-based dice pools.

# \- Opposed roll calculations.

# \- Improved probability visualization.

# 

# \## Contributing

# 

# Bug reports, feature suggestions and contributions are welcome through GitHub Issues and pull requests.

# 

# \## License

# 

# Released under the MIT License. See `LICENSE` for details.

