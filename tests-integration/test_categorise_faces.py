# pylint: disable=missing-module-docstring,missing-class-docstring,missing-function-docstring,duplicate-code,too-many-locals
import os
import shutil
import unittest
from pathlib import Path

from click.testing import CliRunner
from oricat import cli


class TestCategoriseFaces(unittest.TestCase):

    def test_categorise_faces(self):
        data_dir = "examples/fixtures/categorise-faces/"
        input_dir = "stage/test-integration/categorise-faces/input/"
        output_dir = "stage/test-integration/categorise-faces/output/"

        shutil.rmtree("stage/test-integration/categorise-faces/", ignore_errors=True)
        Path(input_dir).mkdir(parents=True, exist_ok=True)
        Path(output_dir).mkdir(parents=True, exist_ok=True)

        for data_file in os.listdir(data_dir):
            src = os.path.join(data_dir, data_file)
            if os.path.isfile(src):
                shutil.copy(src, os.path.join(input_dir, data_file))

        runner = CliRunner()
        result = runner.invoke(
            cli,
            [
                "categorise-faces",
                "--input-dir",
                input_dir,
                "--output-dir",
                output_dir,
            ],
        )
        self.assertEqual(result.exit_code, 0)

        self.assertEqual(
            os.listdir(os.path.join(output_dir, "no-face")), ["cat_no_face_1.jpg"]
        )
        self.assertEqual(
            os.listdir(os.path.join(output_dir, "one-face")), ["person_one_face_1.jpg"]
        )
        self.assertEqual(
            os.listdir(os.path.join(output_dir, "multiple-faces")),
            ["people_multiple_faces_1.jpg"],
        )
        self.assertEqual(os.listdir(input_dir), [])
