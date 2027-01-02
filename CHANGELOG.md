# Changelog
All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## Unreleased

## 2.0.0 - 2027-01-02
### Added
- Add --version flag to show version info
- Add categorise-faces command to categorise images by number of faces

### Changed
- Upgrade PieMaker to 3.1.0
- Upgrade dependencies to latest
- Upgrade Pillow to 12.x, and NumPy to 2.x on Python 3.14, to fix installation on Python 3.14

### Removed
- Remove support for Python 3.10 and 3.11

## 1.0.0 - 2024-08-30
### Added
- Add workflow_dispatch trigger to ci-workflow

### Changed
- Change min Python to 3.10
- Upgrade deps to latest

### Fixed
- Fix {orientation_dir} variable showing up on finished writing log message

## 0.10.0 - 2024-05-25
### Added
- Initial version
