#!/bin/bash

cd "$(dirname "$0")"

export PYTHONPATH="$PWD"

./.venv/bin/python -m streamlit run src/productpilot/ui/app.py