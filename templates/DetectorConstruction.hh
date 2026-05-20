#ifndef {DETECTOR_NAME}_H
#define {DETECTOR_NAME}_H 1

#include "G4VUserDetectorConstruction.hh"
#include "globals.hh"
#include "G4ThreeVector.hh"

class G4VPhysicalVolume;
class G4LogicalVolume;

/// Detector construction class to define materials and geometry.

class {DetectorClassName} : public G4VUserDetectorConstruction
{
public:
    {DetectorClassName}();
    virtual ~{DetectorClassName}();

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
};

#endif