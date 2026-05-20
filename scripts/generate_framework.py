#!/usr/bin/env python3
"""
Physics Framework Generator
Automatically generates complete physics simulation frameworks
"""

import os
import json
import argparse
from pathlib import Path
import shutil

class FrameworkGenerator:
    def __init__(self, framework_name, physics_processes, detector_geometry, particles):
        self.framework_name = framework_name
        self.physics_processes = physics_processes
        self.detector_geometry = detector_geometry
        self.particles = particles
        self.project_dir = Path(f"./{framework_name}")

    def create_directory_structure(self):
        """Create the complete directory structure"""
        dirs = [
            self.project_dir / "Configuration",
            self.project_dir / "Simulator" / "include",
            self.project_dir / "Simulator" / "src",
            self.project_dir / "Analyzer",
            self.project_dir / "Scripts",
            self.project_dir / "Tests",
        ]

        for directory in dirs:
            directory.mkdir(parents=True, exist_ok=True)
            print(f"Created directory: {directory}")

    def generate_json_config(self):
        """Generate sample JSON configuration"""
        config = {
            "verbose": 1,
            "general_particle_source": {
                "settings": {
                    "ene/mono": "3 GeV"
                },
                "beam_on": 1000
            },
            "random_seed": {
                "seed": 178
            },
            "Geometry": {
                "Target": {
                    "Target_Mat": "G4_Pb",
                    "Target_Size": [2.0, "cm", 2.0, "cm", 0.1, "cm"],
                    "Target_Pos": [0.0, "cm", 0.0, "cm", 0.0, "cm"],
                    "Num_Targets": 20,
                    "Target_Spacing": [2.0, "cm"]
                }
            },
            "RootManager": {
                "outfile_Name": f"{self.framework_name.lower()}_output.root",
                "tree_Name": f"{self.framework_name}_Tree"
            },
            "Biasing": {
                "enabled": False,
                "muon_decay_enabled": True,
                "process": "muPairProd",
                "factor": 100.0,
                "targets": [-1]
            }
        }

        config_path = self.project_dir / "Configuration" / f"{self.framework_name.lower()}_config.json"
        with open(config_path, 'w') as f:
            json.dump(config, f, indent=2)
        print(f"Generated configuration: {config_path}")

    def generate_main_cpp(self):
        """Generate main.cpp file"""
        main_content = '''#include "DetectorConstruction.hh"
#include "RunAction.hh"
#include "EventAction.hh"
#include "PrimaryGeneratorAction.hh"
#include "TrackingAction.hh"
#include "SteppingAction.hh"
#include "RootManager.hh"
#include "JSONParser.hh"
#include "SteppingAction.hh"

#include "G4GenericBiasingPhysics.hh"
#include "G4RunManager.hh"
#include "G4UImanager.hh"
#include "G4UIExecutive.hh"
#include "G4VisExecutive.hh"
#include "G4Exception.hh"
#include "G4VProcess.hh"
#include "G4ParticleTable.hh"
#include "G4ios.hh"

#include "G4VModularPhysicsList.hh"
#include "G4VUserPhysicsList.hh"
#include "FTFP_BERT.hh"

#include "Randomize.hh"

#include <iostream>
#include <fstream>
#include <sstream>
#include <string>

using namespace CLHEP;

namespace {
    void PrintIntroduction() {
        G4cout << G4endl;
        G4cout << "**************************************************************" << G4endl;
        G4cout << " ''' + self.framework_name + ''' - Physics Simulation Framework" << G4endl;
        G4cout << "**************************************************************" << G4endl;
    }
}

int main(int argc, char** argv) {
    PrintIntroduction();

    // Initialize parser with configuration file if provided
    JSONParser* configParser = nullptr;
    if (argc > 1) {
        configParser = new JSONParser(argv[1]);
    }

    // Initialize ROOT Manager for output
    RootManager* rootManager = RootManager::Instance();

    // Use configuration values if available, otherwise use defaults
    G4String outputFileName = configParser ? configParser->GetOutputFilename() : "''' + self.framework_name.lower() + '''_output.root";
    G4String treeName = configParser ? configParser->GetTreeName() : "''' + self.framework_name + '''_Tree";

    rootManager->Initialize(outputFileName, treeName);

    // Detect interactive mode (if no arguments) and define UI session
    G4UIExecutive* ui = nullptr;
    if (argc == 1) {
        ui = new G4UIExecutive(argc, argv);
    }

    // Choose the Random engine
    G4Random::setTheEngine(new CLHEP::RanecuEngine);

    // Set the seed for the random number generator from configuration
    G4int seed = configParser ? configParser->GetRandomSeed() : 178;
    G4Random::setTheSeed(seed);

    // Set verbose level
    gVerboseLevel = configParser ? configParser->GetVerboseLevel() : 0;

    // Construct the default run manager (single-threaded)
    G4RunManager* runManager = new G4RunManager;

    // Set mandatory initialization classes
    DetectorConstruction* detConst = new DetectorConstruction();
    runManager->SetUserInitialization(detConst);

    // Physics list - Using FTFP_BERT for high energy physics
    G4VModularPhysicsList* physicsList = new FTFP_BERT;
    physicsList->SetVerboseLevel(0);

    runManager->SetUserInitialization(physicsList);

    // Set user action classes
    RunAction* runAction = new RunAction();
    runManager->SetUserAction(runAction);

    EventAction* eventAction = new EventAction(runAction);
    runManager->SetUserAction(eventAction);

    PrimaryGeneratorAction* primaryGenAction = new PrimaryGeneratorAction();
    if (configParser) {
        G4double muonEnergy = configParser->GetMuonEnergy() * CLHEP::GeV;
        primaryGenAction->SetMuonEnergy(muonEnergy);
    }
    runManager->SetUserAction(primaryGenAction);

    runManager->SetUserAction(new TrackingAction());
    runManager->SetUserAction(new SteppingAction(eventAction));

    // Initialize G4 kernel
    runManager->Initialize();

    // Initialize visualization
    G4VisManager* visManager = new G4VisExecutive;
    visManager->Initialize();

    // Get the pointer to the User Interface manager
    G4UImanager* UImanager = G4UImanager::GetUIpointer();

    if (ui) {
        // Interactive mode
        UImanager->ApplyCommand("/control/execute init_vis.mac");
        if (ui->IsGUI()) {
            UImanager->ApplyCommand("/control/execute gui.mac");
        }
        ui->SessionStart();
        delete ui;
    } else {
        // Batch mode - run the configured number of events
        G4int nEvents = configParser ? configParser->GetBeamOnNumber() : 1000;
        G4String nEventsStr = std::to_string(nEvents);
        UImanager->ApplyCommand("/run/beamOn " + nEventsStr);
    }

    // Finalize ROOT output
    rootManager->Close();

    // Clean up
    if (configParser) {
        delete configParser;
    }

    // Job termination
    delete visManager;
    delete runManager;

    return 0;
}
'''

        main_path = self.project_dir / "Simulator" / "main.cc"
        with open(main_path, 'w') as f:
            f.write(main_content)
        print(f"Generated main file: {main_path}")

    def generate_cmake(self):
        """Generate CMakeLists.txt"""
        cmake_content = f'''cmake_minimum_required(VERSION 3.16)

project({self.framework_name} VERSION 1.0.0 LANGUAGES CXX C)

# Find Geant4
option(WITH_GEANT4_UIVIS "Build example with Geant4 UI and Vis drivers" ON)
if (WITH_GEANT4_UIVIS)
    find_package(Geant4 REQUIRED ui_all vis_all)
else ()
    find_package(Geant4 REQUIRED)
endif ()

# Find ROOT
find_package(ROOT REQUIRED COMPONENTS Core RIO Net Hist Graf Graf3d Gpad Tree Rint Postscript Matrix Physics MathCore Thread MultiProc)

# Include ROOT generated cmake file
include(${{ROOT_USE_FILE}})

# Define source and include directories
set(SIMULATOR_SOURCE_DIR ${{PROJECT_SOURCE_DIR}}/Simulator/src)
set(SIMULATOR_INCLUDE_DIR ${{PROJECT_SOURCE_DIR}}/Simulator/include)

# Collect source files for the simulator
file(GLOB SIMULATOR_SOURCES "${{SIMULATOR_SOURCE_DIR}}/*.cc" "${{SIMULATOR_SOURCE_DIR}}/*.cpp" "${{SIMULATOR_SOURCE_DIR}}/*.cxx")
file(GLOB SIMULATOR_HEADERS "${{SIMULATOR_INCLUDE_DIR}}/*.hh" "${{SIMULATOR_INCLUDE_DIR}}/*.h")

# Create the executable
add_executable({self.framework_name.lower()}_simulator Simulator/main.cc ${{SIMULATOR_SOURCES}})

# Set C++ standard
set_property(TARGET {self.framework_name.lower()}_simulator PROPERTY CXX_STANDARD 17)

# Link libraries
target_link_libraries({self.framework_name.lower()}_simulator ${{Geant4_LIBRARIES}} ${{ROOT_LIBRARIES}})

# Add include directories
target_include_directories({self.framework_name.lower()}_simulator PRIVATE
    ${{PROJECT_SOURCE_DIR}}/Simulator/include
    ${{Geant4_INCLUDE_DIRS}}
    ${{ROOT_INCLUDE_DIRS}}
)

# Find nlohmann/json for JSON configuration support (required)
find_path(NLOHMANN_JSON_INCLUDE_DIR nlohmann/json.hpp)
if(NLOHMANN_JSON_INCLUDE_DIR)
    target_include_directories({self.framework_name.lower()}_simulator PRIVATE ${{NLOHMANN_JSON_INCLUDE_DIR}})
    message(STATUS "JSON configuration support enabled")
else()
    message(FATAL_ERROR "nlohmann/json not found. JSON configuration support is required.")
endif()

message(STATUS "{self.framework_name} project configured successfully")
'''

        cmake_path = self.project_dir / "CMakeLists.txt"
        with open(cmake_path, 'w') as f:
            f.write(cmake_content)
        print(f"Generated CMake file: {cmake_path}")

    def generate_sample_header(self):
        """Generate a sample header file"""
        header_content = f'''#ifndef {self.framework_name.upper()}_DETECTOR_CONSTRUCTION_H
#define {self.framework_name.upper()}_DETECTOR_CONSTRUCTION_H 1

#include "G4VUserDetectorConstruction.hh"
#include "globals.hh"
#include "G4ThreeVector.hh"

class G4VPhysicalVolume;
class G4LogicalVolume;

/// Detector construction class to define materials and geometry.

class DetectorConstruction : public G4VUserDetectorConstruction
{{
public:
    DetectorConstruction();
    virtual ~DetectorConstruction();

public:
    virtual G4VPhysicalVolume* Construct();
    virtual void ConstructSDandField();

    // Methods to configure detector parameters
    void SetTargetMaterial(const G4String& materialName);
    void SetTargetSize(G4double x, G4double y, G4double z);
    void SetTargetPosition(G4double x, G4double y, G4double z);

private:
    void DefineMaterials();

    // World and target volumes
    G4LogicalVolume* fWorldLog;
    G4VPhysicalVolume* fWorldPhys;

    // Target parameters
    G4String fTargetMaterial;
    G4ThreeVector fTargetSize;
    G4ThreeVector fTargetPosition;
}};

#endif
'''

        header_path = self.project_dir / "Simulator" / "include" / "DetectorConstruction.hh"
        with open(header_path, 'w') as f:
            f.write(header_content)
        print(f"Generated sample header: {header_path}")

    def generate_readme(self):
        """Generate README.md"""
        readme_content = f"""# {self.framework_name} Physics Simulation Framework

This is a generated physics simulation framework for {self.framework_name}, built with Geant4 and ROOT.

## Overview

{self.framework_name} is a simulation framework for high-energy physics experiments involving {', '.join(self.particles)} interacting with targets.

## Project Structure

- `Configuration/` - JSON configuration files for simulation parameters
- `Simulator/` - Source code for Geant4 application
  - `include/` - Header files
  - `src/` - Implementation files
- `Analyzer/` - ROOT-based analysis scripts
- `Scripts/` - Helper scripts

## Physics Processes

Implemented processes: {', '.join(self.physics_processes)}

## Detector Geometry

Geometry configuration: {', '.join(self.detector_geometry)}

## Building

```bash
mkdir build && cd build
cmake ..
make -j$(nproc)
```

## Running a Simulation

```bash
# From build directory
./{self.framework_name.lower()}_simulator ../Configuration/{self.framework_name.lower()}_config.json
```

## Analysis

```bash
# Analyze results with ROOT
root -l '../Analyzer/{self.framework_name.lower()}_analysis.cxx'
```
"""

        readme_path = self.project_dir / "README.md"
        with open(readme_path, 'w') as f:
            f.write(readme_content)
        print(f"Generated README: {readme_path}")

    def generate_framework(self):
        """Generate the complete framework"""
        print(f"Generating physics framework: {self.framework_name}")
        print(f"Processes: {self.physics_processes}")
        print(f"Geometry: {self.detector_geometry}")
        print(f"Particles: {self.particles}")

        self.create_directory_structure()
        self.generate_json_config()
        self.generate_main_cpp()
        self.generate_cmake()
        self.generate_sample_header()
        self.generate_readme()

        print(f"\nFramework '{self.framework_name}' generated successfully!")
        print(f"Directory: {self.project_dir.absolute()}")

def main():
    parser = argparse.ArgumentParser(description='Generate physics simulation framework')
    parser.add_argument('name', help='Framework name')
    parser.add_argument('--processes', nargs='+', default=['scattering'],
                        help='Physics processes to include')
    parser.add_argument('--geometry', nargs='+', default=['simple_detector'],
                        help='Detector geometry configuration')
    parser.add_argument('--particles', nargs='+', default=['electrons', 'photons'],
                        help='Particle types to simulate')

    args = parser.parse_args()

    generator = FrameworkGenerator(
        framework_name=args.name,
        physics_processes=args.processes,
        detector_geometry=args.geometry,
        particles=args.particles
    )

    generator.generate_framework()

if __name__ == "__main__":
    main()