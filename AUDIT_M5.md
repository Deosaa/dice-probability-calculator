# M5 packaging audit

- M4 source retained; dice.py compared byte-for-byte against M4.
- 36 test executions passed on Linux, Python 3.13.5, with Xvfb; see TEST_RESULTS_M5.txt.
- Both workflow files parsed successfully as YAML; GitHub execution has not been verified.
- PyInstaller 6.12.0 is pinned for Windows Python 3.12 builds only; no runtime dependencies added.
- Windows build workflow tests, packages, checks process survival and uploads a ZIP. Process survival is not full GUI verification.
- MIT license added with generic contributor attribution; owner should confirm attribution before publication.
- No native executable built or tested here. No repository created, pushed or released. Windows CI and manual executable smoke tests remain release gates.
