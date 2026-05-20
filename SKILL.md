---
name: physics-framework-generator
description: Generate complete physics simulation frameworks with Geant4, ROOT integration, configurable components, and analysis tools. Use this skill when the user wants to create new simulation frameworks similar to DREAMuS.
---

# Physics Framework Generator

A meta-skill for generating complete physics simulation frameworks with Geant4 integration, ROOT-based data analysis, JSON configuration management, and comprehensive analysis tools.

## Overview

This skill generates complete, production-ready physics simulation frameworks with all necessary components for high-energy physics experiments. It follows best practices from established frameworks like DREAMuS and Darkshine.

## When to Use This Skill

Use this skill when the user wants to:
- Generate a complete Geant4-based physics simulation framework
- Create configurable simulation systems with JSON parameters
- Build ROOT-based analysis pipelines
- Develop modular simulation architectures
- Create custom particle physics experiment frameworks

## Generated Framework Components

### 1. Core Architecture
The skill generates a complete framework with:

```
Project/
├── Configuration/
│   ├── [experiment]_config.json
│   └── [particle]_settings.json
├── Simulator/
│   ├── include/
│   │   ├── DetectorConstruction.hh
│   │   ├── PrimaryGeneratorAction.hh
│   │   ├── PhysicsList.hh
│   │   ├── [CustomPhysicsProcess].hh
│   │   ├── EventAction.hh
│   │   ├── SteppingAction.hh
│   │   ├── TrackingAction.hh
│   │   ├── RunAction.hh
│   │   ├── RootManager.hh
│   │   ├── JSONParser.hh
│   │   ├── [EventData].hh
│   │   └── [ParticleData].hh
│   └── src/
│       ├── DetectorConstruction.cc
│       ├── PrimaryGeneratorAction.cc
│       ├── PhysicsList.cc
│       ├── [CustomPhysicsProcess].cc
│       ├── EventAction.cc
│       ├── SteppingAction.cc
│       ├── TrackingAction.cc
│       ├── RunAction.cc
│       ├── RootManager.cc
│       ├── JSONParser.cc
│       ├── [EventData].cc
│       └── [ParticleData].cc
├── Analyzer/
│   ├── [experiment]_analysis.cxx
│   └── [particle]_analysis_templates.cxx
├── Scripts/
│   ├── run_simulation.sh
│   ├── build_framework.sh
│   └── analyze_results.py
├── CMakeLists.txt
├── README.md
└── CLAUDE.md
```

### 2. Configuration System
- JSON-based configuration with schema validation
- Parameterizable physics processes
- Adjustable geometry settings
- Customizable analysis parameters

### 3. Geant4 Integration
- Full detector construction system
- Event management and tracking
- Physics process implementation
- Action management classes

### 4. Data Framework
- Custom event classes following established patterns
- Particle data structures with complete kinematics
- Serialization to ROOT files
- Configurable tree structures

### 5. Analysis Pipeline
- ROOT-based analysis scripts
- RDataFrame integration for efficient processing
- Pre-built analysis templates
- Visualization and plotting tools

## Generation Workflow

### Step 1: Requirements Analysis
Determine:
- Physics processes to simulate
- Detector geometry requirements
- Particle types involved
- Analysis needs
- Performance requirements

### Step 2: Architecture Generation
Generate the complete file structure with:
- Proper inheritance hierarchies
- Configurable physics parameters
- Modular design patterns
- Unit consistency

### Step 3: Configuration Schema Creation
Create JSON schemas for:
- Geometry parameters
- Physics settings
- Analysis options
- Output specifications

### Step 4: Implementation Generation
Create complete implementations for:
- All Geant4 user classes
- Custom physics processes
- Data structures
- Analysis routines

### Step 5: Build System Setup
Configure:
- CMake build system
- Dependency management
- Compiler optimizations
- Testing framework

## Physics Process Template System

The skill includes templates for common physics processes:
- Particle decay chains
- Interaction cross-sections
- Radiation processes
- Custom BSM physics

## Code Quality Standards

Generated frameworks include:
- Comprehensive error handling
- Proper memory management
- Documentation standards
- Unit consistency
- Performance optimizations
- Configurability

## Customization Options

### Particle Types
- Elementary particles (e-, μ-, τ-, γ, etc.)
- Hadrons (π, K, p, n, etc.)
- Custom BSM particles
- Composite particles

### Detector Systems
- Calorimeters
- Tracking detectors
- Magnetic spectrometers
- Custom geometries

### Physics Processes
- Electromagnetic interactions
- Hadronic processes
- Decay chains
- Custom BSM interactions

## Output Formats

Frameworks support:
- ROOT tree structures
- JSON event dumps
- HDF5 compatibility
- Standard particle physics formats

## Integration Features

Generated frameworks include:
- Geant4-G4 integration
- ROOT-RDataFrame pipeline
- External database connectivity
- Grid computing readiness

## Quality Assurance

Each generated framework includes:
- Unit tests for all components
- Integration tests
- Performance benchmarks
- Physics validation tools
- Code coverage analysis

## Example Usage Pattern

```
# Define requirements
physics_processes: [lepton_flavor_violation, dark_matter_production]
detector_geometry: [lead_targets, magnetic_field]
particles: [muons, electrons, dark_matter_candidates]

# Generate framework
generate_framework(
  name="MyExperiment",
  physics_processes=[...],
  geometry=[...],
  analysis_requirements=[...]
)

# Generated result includes complete, buildable framework
```

## Best Practices Implementation

The generated frameworks follow:
- Object-oriented design patterns
- Separation of concerns
- Configurable components
- Extensible architecture
- Performance considerations
- Physics accuracy standards