# Physics Framework Generator

A comprehensive skill for generating complete physics simulation frameworks with Geant4 and ROOT integration.

## Directory Structure

```
framework_generator.skill/
├── SKILL.md              # Skill definition and instructions
├── scripts/              # Generation scripts
│   ├── generate_framework.py     # Main framework generation logic
│   ├── create_framework.sh       # Command-line interface
│   └── templates/               # Code templates for various components
│       ├── DetectorConstruction.hh
│       ├── DetectorConstruction.cc
│       ├── PhysicsProcess.hh
│       ├── PhysicsProcess.cc
│       ├── EventData.hh
│       ├── EventData.cc
│       └── AnalysisTemplate.cxx
├── config/               # Configuration and parameters
│   ├── default_config.json
│   └── physics_processes.json
├── README.md            # Usage documentation
└── examples/            # Sample generated frameworks
    ├── muon_experiment/
    └── electron_scattering/
```

## Capabilities

This skill enables Claude to:

1. **Generate Framework Components:**
   - Complete directory structures
   - Geant4 user classes (DetectorConstruction, PhysicsList, etc.)
   - Data classes following standard patterns
   - Configuration files in JSON format
   - Build systems (CMakeLists.txt)
   - Analysis scripts

2. **Configure Physics Processes:**
   - Elementary particle interactions
   - Decay chains
   - Custom BSM processes
   - Cross-section calculations

3. **Set Up Detector Geometries:**
   - Multiple target configurations
   - Magnetic field setups
   - Detector positioning
   - Material definitions

4. **Integration Features:**
   - ROOT-based analysis
   - JSON configuration management
   - Event serialization
   - Particle tracking systems

## Usage Examples

### Example 1: Generate Muon Scattering Experiment
```
Generate a complete muon scattering experiment framework with:
- 20-target lead array
- 3 GeV muon beam
- Lepton flavor violation processes
- ROOT-based analysis pipeline
```

### Example 2: Create Electron Detection System
```
Create an electron detection system with:
- Tracker and calorimeter
- Bremsstrahlung processes
- Full event reconstruction
- Custom analysis tools
```

### Example 3: Custom BSM Framework
```
Design a custom Beyond Standard Model search framework with:
- Specialized particle definitions
- Unique interaction processes
- Dedicated analysis channels
- Optimized event reconstruction
```

## Internal Workflow

1. **Requirements Analysis:** Parse user specifications
2. **Component Selection:** Choose appropriate Geant4 classes
3. **Template Instantiation:** Generate code from templates
4. **Configuration Generation:** Create JSON parameters
5. **Build System Setup:** Configure CMake/Makefiles
6. **Validation:** Verify framework completeness

## Templates Available

- Detector Construction Classes
- Physics Process Implementations
- Data Classes (Events, Particles)
- Action Classes (Event, Stepping, Tracking)
- Analysis Pipelines
- Configuration Files
- Build Systems

## Customization Parameters

The generator accepts parameters for:
- Physics processes
- Detector geometry
- Particle types
- Analysis requirements
- Performance needs
- File I/O configurations

## Quality Standards

Generated frameworks include:
- Proper error handling
- Memory management
- Unit consistency
- Code documentation
- Testing scaffolding
- Performance optimization