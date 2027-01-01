# pylint: disable=missing-module-docstring,missing-class-docstring,missing-function-docstring
from unittest.mock import MagicMock, call, patch
import os
import unittest

from oricat.categorise_faces import (
    MODEL_PATH,
    _categorise_faces,
    _categorise_faces_images,
    _count_faces,
    _create_face_detector,
    _read_faces_images,
    _write_faces_images,
)


def _mock_img(width, height):
    img = MagicMock()
    img.shape = (height, width, 3)
    return img


class TestCategoriseFaces(unittest.TestCase):

    def test_model_is_bundled(self):
        self.assertTrue(os.path.isfile(MODEL_PATH))

    @patch("oricat.categorise_faces.os.path.isfile")
    @patch("oricat.categorise_faces.os.listdir")
    def test_read_faces_images(self, func_listdir, func_isfile):
        logger = MagicMock()
        func_listdir.return_value = [
            "b.JPG",
            "a.jpeg",
            "c.png",
            "d.gif",
            "e.txt",
            "somedir.jpg",
        ]
        func_isfile.side_effect = lambda path: not path.endswith("somedir.jpg")

        images = _read_faces_images("some/in", logger)

        self.assertEqual(images, ["a.jpeg", "b.JPG", "c.png"])
        logger.info.assert_has_calls(
            [
                call("Reading images from %s...", "some/in"),
                call("Found %s images in %s", 3, "some/in"),
            ]
        )

    @patch("oricat.categorise_faces.cv2.FaceDetectorYN.create")
    def test_create_face_detector(self, func_create):
        func_create.return_value = "detector"

        detector = _create_face_detector(0.8)

        self.assertEqual(detector, "detector")
        func_create.assert_called_once_with(MODEL_PATH, "", (320, 320), 0.8, 0.3, 5000)

    @patch("oricat.categorise_faces.cv2.resize")
    def test_count_faces_small_image_is_not_resized(self, func_resize):
        detector = MagicMock()
        img = _mock_img(640, 480)
        detector.detect.return_value = (1, ["face1", "face2"])

        self.assertEqual(_count_faces(detector, img), 2)
        func_resize.assert_not_called()
        detector.setInputSize.assert_called_once_with((640, 480))
        detector.detect.assert_called_once_with(img)

    @patch("oricat.categorise_faces.cv2.resize")
    def test_count_faces_large_image_is_resized(self, func_resize):
        detector = MagicMock()
        img = _mock_img(4000, 3000)
        resized_img = _mock_img(1280, 960)
        func_resize.return_value = resized_img
        detector.detect.return_value = (1, ["face1"])

        self.assertEqual(_count_faces(detector, img), 1)
        self.assertEqual(func_resize.call_args[0][1], (1280, 960))
        detector.setInputSize.assert_called_once_with((1280, 960))
        detector.detect.assert_called_once_with(resized_img)

    def test_count_faces_no_face(self):
        detector = MagicMock()
        detector.detect.return_value = (1, None)

        self.assertEqual(_count_faces(detector, _mock_img(100, 100)), 0)

    @patch("oricat.categorise_faces._count_faces")
    @patch("oricat.categorise_faces.cv2.imread")
    def test_categorise_faces_images(self, func_imread, func_count_faces):
        logger = MagicMock()
        func_imread.side_effect = ["img0", "img1", None, "img2", "img3"]
        func_count_faces.side_effect = [0, 1, 2, 5]

        result = _categorise_faces_images(
            "some/in",
            ["none.jpg", "one.jpg", "broken.jpg", "two.jpg", "five.jpg"],
            "detector",
            logger,
        )

        self.assertEqual(result, (["none.jpg"], ["one.jpg"], ["two.jpg", "five.jpg"]))
        func_count_faces.assert_has_calls(
            [
                call("detector", "img0"),
                call("detector", "img1"),
                call("detector", "img2"),
                call("detector", "img3"),
            ]
        )
        logger.warning.assert_called_once_with(
            "Unable to read %s, skipping", "broken.jpg"
        )
        logger.info.assert_has_calls(
            [
                call("Found %s no face images", 1),
                call("Found %s one face images", 1),
                call("Found %s multiple faces images", 2),
            ]
        )

    @patch("oricat.categorise_faces.os.rename")
    @patch("oricat.categorise_faces.os.makedirs")
    @patch("oricat.categorise_faces.os.path.exists")
    def test_write_faces_images_creates_dir(
        self, func_exists, func_makedirs, func_rename
    ):
        logger = MagicMock()
        func_exists.return_value = False

        _write_faces_images(["a.jpg", "b.jpg"], "one-face", "in", "out", logger)

        func_makedirs.assert_called_once_with(os.path.join("out", "one-face"))
        func_rename.assert_has_calls(
            [
                call(
                    os.path.join("in", "a.jpg"),
                    os.path.join("out", "one-face", "a.jpg"),
                ),
                call(
                    os.path.join("in", "b.jpg"),
                    os.path.join("out", "one-face", "b.jpg"),
                ),
            ]
        )

    @patch("oricat.categorise_faces.os.rename")
    @patch("oricat.categorise_faces.os.makedirs")
    @patch("oricat.categorise_faces.os.path.exists")
    def test_write_faces_images_skips_makedirs_when_dir_exists(
        self, func_exists, func_makedirs, func_rename
    ):
        logger = MagicMock()
        func_exists.return_value = True

        _write_faces_images([], "no-face", "in", "out", logger)

        func_makedirs.assert_not_called()
        func_rename.assert_not_called()

    @patch("oricat.categorise_faces._write_faces_images")
    @patch("oricat.categorise_faces._categorise_faces_images")
    @patch("oricat.categorise_faces._create_face_detector")
    @patch("oricat.categorise_faces._read_faces_images")
    @patch("oricat.categorise_faces.init")
    def test_categorise_faces(  # pylint: disable=too-many-arguments,too-many-positional-arguments
        self,
        func_init,
        func_read_faces_images,
        func_create_face_detector,
        func_categorise_faces_images,
        func_write_faces_images,
    ):
        logger = MagicMock()
        func_init.return_value = logger
        func_read_faces_images.return_value = ["a.jpg", "b.jpg", "c.jpg"]
        func_create_face_detector.return_value = "detector"
        func_categorise_faces_images.return_value = (["a.jpg"], ["b.jpg"], ["c.jpg"])

        _categorise_faces("in", "out", 0.7)

        func_read_faces_images.assert_called_once_with("in", logger)
        func_create_face_detector.assert_called_once_with(0.7)
        func_categorise_faces_images.assert_called_once_with(
            "in", ["a.jpg", "b.jpg", "c.jpg"], "detector", logger
        )
        func_write_faces_images.assert_has_calls(
            [
                call(["a.jpg"], "no-face", "in", "out", logger),
                call(["b.jpg"], "one-face", "in", "out", logger),
                call(["c.jpg"], "multiple-faces", "in", "out", logger),
            ]
        )
