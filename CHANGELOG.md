# Changelog

## 16/12/2026

- Folder structure created based on [Packaging Python Projects Guide](https://packaging.python.org/en/latest/tutorials/packaging-projects/)
- Added the actual analyzer implementation module (`analyzer.py` with a `class WOA`)
- Added empty files for later development


## 17/12/2026

- Unused files is removed (`__main__.py`, `test_analyzer_fit.py`, `test_analyzer_sample.py`)
- Package names is shortened to WordOrderAnalyzer
- Basic unittest has been implemented and verified to pass (`test_analyzer.py`)
- `pyproject.toml` and `README` is now updated to the new info
- WOA does no longer persist the uniqueToken list (After fitting, they are removed to reduce space)
- Updated `.gitignore`
- Updated `README.md`
- Updated `pyproject.toml`
- Added `requirements.txt`


## 19/12/2026

- Created a method `_getValidIndexToken()`, for repeated use in `sample()`
- Updated pyproject.toml version to 1.0.1
- Updated README infos
- Added more strict test to ensure the output is as intended by design
- Created a method `_getValidIndexToken()`, for repeated use in `sample()`
- Updated pyproject.toml version to 1.0.1
- Updated README infos
- Added more strict test to ensure the output is as intended by design
- New parameter `weighted` on method `sample()`, this can be utilized to get more accurate sampling distribution to the training data
- New Unit test has been added to verify the new parameter `weighted`
- All of the python scripts has been linted by autopep8


## 20/12/2026

- Private Attributes and Getter (_tokenPattern, _reverse, _isFitted)
- Old equivalent attributes of the first point is now deprecated.
- Adjusted the unit test to use the Getter
- Cleaned README for readability


## 23/12/2026

- Added `CHANGELOG.md`, currently filled with all changelog from the previous PR including this one
- Added deprecation details on the markdown for WOA class: `index2Token, token2Index, and adjacencyMatrix`
- Added more concise comment for each collections of instance methods based on their role/use
- Lint of all the python scripts


## 27/12/2026 (2.0.0 & 2.0.1)

**CAUTION:** Contain breaking changes, please update your code accordingly.

- Added `BaseWOA` class for inheritance between `WOA` and `EfficientWOA`
- Added `EfficientWOA` class for large text data analysis
- Added `test_efficient_analyzer` module for `EfficientWOA`
- Remove deprecation details (Reasons: The original `WOA` is not replaced by `EfficientWOA`)
- Updated internal variable names to avoid confusion
- Created a module to store reusable public function
- Updated and cleaned markdown files

