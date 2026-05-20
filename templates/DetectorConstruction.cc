#include "{DetectorClassName}.hh"

#include "G4RunManager.hh"
#include "G4NistManager.hh"
#include "G4Box.hh"
#include "G4LogicalVolume.hh"
#include "G4PVPlacement.hh"
#include "G4SystemOfUnits.hh"
#include "G4VisAttributes.hh"
#include "G4Colour.hh"

{DetectorClassName}::{DetectorClassName}()
: G4VUserDetectorConstruction(),
  fWorldLog(nullptr),
  fWorldPhys(nullptr),
  fTargetMaterial("G4_Pb"),  // Default to lead
  fTargetSize(5.0*cm, 5.0*cm, 0.1*cm),  // Default target size
  fTargetPosition(0.0, 0.0, 0.0)
{
    DefineMaterials();
}

{DetectorClassName}::~{DetectorClassName}()
{ }

void {DetectorClassName}::DefineMaterials()
{
    // Get nist material manager
    G4NistManager* nist = G4NistManager::Instance();

    // Define target material based on configuration
    G4Material* targetMaterialPtr = nist->FindOrBuildMaterial(fTargetMaterial);
}

G4VPhysicalVolume* {DetectorClassName}::Construct()
{
    // World volume
    G4double worldSize = 100.0*cm;
    G4Box* worldSolid = new G4Box("World", worldSize, worldSize, worldSize);

    fWorldLog = new G4LogicalVolume(worldSolid, /*world material*/, "World");
    fWorldLog->SetVisAttributes(G4VisAttributes::GetInvisible());

    fWorldPhys = new G4PVPlacement(0, G4ThreeVector(), fWorldLog, "World", 0, false, 0);

    // Create target
    G4Box* targetSolid = new G4Box("Target",
                                    fTargetSize.x()/2.0,
                                    fTargetSize.y()/2.0,
                                    fTargetSize.z()/2.0);

    G4LogicalVolume* targetLog = new G4LogicalVolume(targetSolid, /*target material*/, "Target");

    // Set target color to yellow for visibility
    G4VisAttributes* targetVisAtt = new G4VisAttributes(G4Colour(1.0, 1.0, 0.0)); // Yellow
    targetVisAtt->SetVisibility(true);
    targetLog->SetVisAttributes(targetVisAtt);

    // Place the target at configured position
    G4VPhysicalVolume* targetPhys = new G4PVPlacement(0,
                                                      G4ThreeVector(fTargetPosition.x(),
                                                                   fTargetPosition.y(),
                                                                   fTargetPosition.z()),
                                                      targetLog, "Target",
                                                      fWorldLog, false, 0, true);

    return fWorldPhys;
}

void {DetectorClassName}::SetTargetMaterial(const G4String& materialName)
{
    fTargetMaterial = materialName;
    DefineMaterials();

    // If geometry already constructed, need to rebuild
    if (fWorldLog) {
        G4RunManager::GetRunManager()->GeometryHasBeenModified();
    }
}

void {DetectorClassName}::SetTargetSize(G4double x, G4double y, G4double z)
{
    fTargetSize.set(x, y, z);

    // If geometry already constructed, need to rebuild
    if (fWorldLog) {
        G4RunManager::GetRunManager()->GeometryHasBeenModified();
    }
}

void {DetectorClassName}::SetTargetPosition(G4double x, G4double y, G4double z)
{
    fTargetPosition.set(x, y, z);

    // If geometry already constructed, need to rebuild
    if (fWorldLog) {
        G4RunManager::GetRunManager()->GeometryHasBeenModified();
    }
}