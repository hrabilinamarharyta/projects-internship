#!/usr/bin/env bash
set -e

if [ -d ".venv" ]; then
  source .venv/bin/activate
elif [ -d "venv" ]; then
  source venv/bin/activate
fi

# Install required libraries
if [ -f "requirements.txt" ]; then
  echo "Installing dependencies from requirements.txt..."
  pip install -r requirements.txt
else
  echo "requirements.txt not found, skipping installation."
fi

export PYTHONPATH=$(pwd)

export SERVER_CONFIG_PATH="config/server_config.json"
export SENSORS_CONFIG_PATH="config/sensors.json"

uvicorn src.aether.main:app \
  --host 127.0.0.1 \
  --port 8000 \
  --reload