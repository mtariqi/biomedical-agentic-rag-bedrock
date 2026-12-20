#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
source "$HOME/miniforge3/etc/profile.d/conda.sh"
conda activate tnbc-literature
sha256sum -c inputs.sha256
python -m unittest test_v5
exec python synthesis_v5.py "$@"
