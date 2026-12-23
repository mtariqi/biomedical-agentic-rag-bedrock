#!/usr/bin/env bash
# ==============================================================================
# Project     : biomedical-agentic-rag-bedrock
# File        : tnbc_local/run_synthesis_v5.sh
# Author      : Md Tariqul Islam | Northeastern University
# Affiliation : SCIRED | Ada Forsyth Institute | University of Western Florida |
#               University of Arkansas for Medical Sciences
# ==============================================================================

set -eu
cd "$(dirname "$0")"
source "$HOME/miniforge3/etc/profile.d/conda.sh"
conda activate tnbc-literature
sha256sum -c inputs.sha256
python -m unittest test_v5
exec python synthesis_v5.py "$@"
