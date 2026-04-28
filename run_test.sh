#!/bin/bash
set -eo pipefail

export PYTHONDONTWRITEBYTECODE=1
export PYTHONUNBUFFERED=1
export CI=true

cd /workspace/voice-changer

rm -rf .pytest_cache tests/__pycache__

python -m pytest tests/ -v --tb=short -p no:cacheprovider --no-cov

