#!/bin/sh
# Run from the repository folder. Installs the narration voice (open source Kokoro).
set -e
pip install --break-system-packages -q kokoro-onnx soundfile opencv-python-headless
mkdir -p models && cd models
B=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
[ -f voices-v1.0.bin ] || curl -fsSL -O $B/voices-v1.0.bin
[ -f kokoro-v1.0.onnx ] || curl -fsSL -O $B/kokoro-v1.0.onnx
