"""Categorise faces module for oricat."""

import os

import cv2

from .logger import init

MODEL_PATH = os.path.join(
    os.path.dirname(__file__), "models", "face_detection_yunet_2023mar.onnx"
)

# Images are downscaled to this maximum length on their longer side before detection,
# which keeps detection fast on high resolution photos, and allows YuNet to detect
# close-up faces that would otherwise be too large for its detection anchors
MAX_DETECTION_SIZE = 1280

DEFAULT_SCORE_THRESHOLD = 0.9
NMS_THRESHOLD = 0.3
TOP_K = 5000


def _read_faces_images(input_dir: str, logger) -> list:
    """Read images from the input directory."""

    logger.info("Reading images from %s...", input_dir)

    exts = [".jpg", ".jpeg", ".png"]
    images = []
    for image in sorted(os.listdir(input_dir)):
        if os.path.isfile(os.path.join(input_dir, image)) and image.lower().endswith(
            tuple(exts)
        ):
            logger.debug("Found %s", image)
            images.append(image)

    logger.info("Found %s images in %s", len(images), input_dir)

    return images


def _create_face_detector(score_threshold: float):
    """Create YuNet face detector with the bundled model."""
    # pylint: disable=no-member

    return cv2.FaceDetectorYN.create(
        MODEL_PATH, "", (320, 320), score_threshold, NMS_THRESHOLD, TOP_K
    )


def _count_faces(detector, img) -> int:
    """Count the number of faces detected in an image."""
    # pylint: disable=no-member

    height, width = img.shape[:2]
    scale = MAX_DETECTION_SIZE / max(height, width)
    if scale < 1:
        width, height = int(width * scale), int(height * scale)
        img = cv2.resize(img, (width, height), interpolation=cv2.INTER_AREA)

    detector.setInputSize((width, height))
    _, faces = detector.detect(img)

    return 0 if faces is None else len(faces)


def _categorise_faces_images(input_dir: str, images: list, detector, logger) -> tuple:
    """Categorise images based on the number of faces: no face, one face, and multiple faces."""
    # pylint: disable=no-member

    logger.info("Categorising %s images...", len(images))

    no_face_images = []
    one_face_images = []
    multiple_faces_images = []

    for image in images:
        img = cv2.imread(os.path.join(input_dir, image))
        if img is None:
            logger.warning("Unable to read %s, skipping", image)
            continue

        faces_count = _count_faces(detector, img)
        logger.debug("%s has %s face(s)", image, faces_count)
        if faces_count == 0:
            no_face_images.append(image)
        elif faces_count == 1:
            one_face_images.append(image)
        else:
            multiple_faces_images.append(image)

    logger.info("Found %s no face images", len(no_face_images))
    logger.info("Found %s one face images", len(one_face_images))
    logger.info("Found %s multiple faces images", len(multiple_faces_images))

    return (no_face_images, one_face_images, multiple_faces_images)


def _write_faces_images(
    images: list, category: str, input_dir: str, output_dir: str, logger
) -> None:
    """Write images to the output directory based on the faces category as sub-directory."""

    category_dir = os.path.join(output_dir, category)
    logger.info("Writing %s %s images to %s...", len(images), category, category_dir)

    if not os.path.exists(category_dir):
        os.makedirs(category_dir)

    for image in images:
        logger.debug("Writing %s to %s/", image, category_dir)
        os.rename(os.path.join(input_dir, image), os.path.join(category_dir, image))

    logger.info(
        "Finished writing %s %s images to %s", len(images), category, category_dir
    )


def _categorise_faces(
    input_dir: str,
    output_dir: str,
    score_threshold: float = DEFAULT_SCORE_THRESHOLD,
) -> None:
    """Categorise image files based on the number of faces:
    no face, one face, and multiple faces, one directory for each.
    """

    logger = init()

    images = _read_faces_images(input_dir, logger)
    detector = _create_face_detector(score_threshold)

    no_face_images, one_face_images, multiple_faces_images = _categorise_faces_images(
        input_dir, images, detector, logger
    )

    _write_faces_images(no_face_images, "no-face", input_dir, output_dir, logger)
    _write_faces_images(one_face_images, "one-face", input_dir, output_dir, logger)
    _write_faces_images(
        multiple_faces_images, "multiple-faces", input_dir, output_dir, logger
    )
