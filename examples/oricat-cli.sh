#!/bin/sh
set -o errexit
set -o nounset

echo "\n\n========================================"
echo "Show help guide: oricat --help"
oricat --help

printf "\n\n========================================\n"
printf "Show version info: oricat --version\n"
oricat --version

echo "\n\n========================================"
echo "Prepare data"
mkdir -p ../stage/examples/input/
cp fixtures/categorise/*.* ../stage/examples/input/categorise/
mkdir -p ../stage/examples/input/categorise-faces/
cp fixtures/categorise-faces/*.* ../stage/examples/input/categorise-faces/

echo "\n\n========================================"
echo "Run command with specified input output dirs:"
echo "oricat categorise-orientation --input-dir ../stage/examples/input/categorise/ --output-dir ../stage/output/categorise/"
oricat categorise-orientation --input-dir ../stage/examples/input/categorise/ --output-dir ../stage/output/categorise/

echo "\n\n========================================"
echo "Categorise images by number of faces:"
echo "oricat categorise-faces --input-dir ../stage/examples/input/categorise-faces/ --output-dir ../stage/output/categorise-faces/"
oricat categorise-faces --input-dir ../stage/examples/input/categorise-faces/ --output-dir ../stage/output/categorise-faces/
