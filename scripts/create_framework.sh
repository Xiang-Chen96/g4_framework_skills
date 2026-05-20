#!/bin/bash
# Generate a complete physics simulation framework

FRAMEWORK_NAME=${1:-"MyExperiment"}
PHYSICS_PROCESSES=${2:-"scattering,decay"}
GEOMETRY=${3:-"tracker,calorimeter"}
PARTICLES=${4:-"electrons,photons"}

echo "Generating physics framework: $FRAMEWORK_NAME"
echo "Physics processes: $PHYSICS_PROCESSES"
echo "Detector geometry: $GEOMETRY"
echo "Particle types: $PARTICLES"

# Run the framework generator
python scripts/generate_framework.py "$FRAMEWORK_NAME" \
    --processes $(echo $PHYSICS_PROCESSES | tr ',' ' ') \
    --geometry $(echo $GEOMETRY | tr ',' ' ') \
    --particles $(echo $PARTICLES | tr ',' ' ')

echo "Framework generation complete!"
echo "Navigate to the $FRAMEWORK_NAME directory to build and run."