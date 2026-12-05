#!/bin/bash

echo "Starting EV Battery Pipeline..."

echo "Running data extraction..."
python src/extract.py

echo "Running data transformation..."
python src/transform.py

echo "Pipeline execution completed!"