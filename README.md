<!-- BEGIN:AVATAR -->
![Avatar](avatar.jpg)
<!-- END:AVATAR -->

<!-- BEGIN:BADGES -->
[![Build Status](https://github.com/cliffano/oricat/workflows/CI/badge.svg)](https://github.com/cliffano/oricat/actions?query=workflow%3ACI)
[![Code Scanning Status](https://github.com/cliffano/oricat/workflows/CodeQL/badge.svg)](https://github.com/cliffano/oricat/actions?query=workflow%3ACodeQL)
[![Dependencies Status](https://img.shields.io/librariesio/release/pypi/oricat)](https://libraries.io/npm/oricat)
[![Security Status](https://snyk.io/test/github/cliffano/oricat/badge.svg)](https://snyk.io/test/github/cliffano/oricat)
[![Published Version](https://img.shields.io/pypi/v/oricat.svg)](https://pypi.python.org/pypi/oricat)
<!-- END:BADGES -->

# Oricat

Oricat is a Python CLI for categorising image files by orientation.

Given a folder of images, Oricat will organise those files by orientation into subfolders `landscape`, `portrait`, and `square`.

## Installation

```text
pip3 install oricat
```

## Usage

### Categorise images by orientation

Command:

```text
oricat categorise-orientation --input-dir some/input/folder/ --output-dir some/output/folder/
```

The categorised images will then be moved to:

* `some/output/folder/landscape` for images having landscape orientation
* `some/output/folder/portrait` for images having portrait orientation
* `some/output/folder/square` for images having square orientation

### Categorise images by number of faces

Command:

```text
oricat categorise-faces --input-dir some/input/folder/ --output-dir some/output/folder/
```

The categorised images will then be moved to:

* `some/output/folder/no-face` for images without any face
* `some/output/folder/one-face` for images having exactly one face
* `some/output/folder/multiple-faces` for images having two or more faces

Faces are detected using the [YuNet](https://github.com/opencv/opencv_zoo/tree/main/models/face_detection_yunet) face detection model bundled with Oricat. Each detected face has a confidence score between 0 and 1, and only faces scoring at least `--score-threshold` (default `0.9`) are counted. Lower it to detect more faces, e.g. in crowded or dimly lit photos, raise it to reduce false positives:

```text
oricat categorise-faces --input-dir some/input/folder/ --output-dir some/output/folder/ --score-threshold 0.8
```

This only detects faces, it doesn't identify whose faces they are.

### Blur license plates in car images

Command:

```text
oricat blur-plates --input-dir some/input/folder/ --output-dir some/output/folder/
```

License plates detected in the images will be blurred. Processed images are written to the output directory preserving the original filenames.

## Colophon

YuNet face detection model `oricat/models/face_detection_yunet_2023mar.onnx` is from [OpenCV Zoo](https://github.com/opencv/opencv_zoo/tree/main/models/face_detection_yunet), licensed under the MIT License.

Face fixture images in `examples/fixtures/categorise-faces/` are public domain photos from [NASA Image and Video Library](https://images.nasa.gov/) (`jsc2003e41874` and `STS051-S-002`).

<!-- BEGIN:DEVELOPERS_GUIDE -->
[Developer's Guide](https://cliffano.github.io/developers-guide-python.html)
<!-- END:DEVELOPERS_GUIDE -->

<!-- BEGIN:BUILD_REPORTS -->
Build reports:

* [Lint report](https://cliffano.github.io/oricat/lint/pylint/index.html)
* [Code complexity report](https://cliffano.github.io/oricat/complexity/radon/index.html)
* [Unit tests report](https://cliffano.github.io/oricat/test/pytest/index.html)
* [Test coverage report](https://cliffano.github.io/oricat/coverage/coverage/index.html)
* [Integration tests report](https://cliffano.github.io/oricat/test-integration/pytest/index.html)
* [API Documentation](https://cliffano.github.io/oricat/doc/sphinx/index.html)

<!-- END:BUILD_REPORTS -->
