from roboflow import Roboflow
import sys

# Paste your API key directly here (temporary, we'll remove it after)
API_KEY = "A0QPwFzlx38s8I6IQCfA"


rf = Roboflow(api_key=API_KEY)

print("\n" + "="*60)
print("Downloading FabricClassv2...")
print("="*60)

try:
    project = rf.workspace("fabric-classification").project("fabricclassv2")
    version = project.version(2)
    print(f"Project: {project.name}, Version: {version.version}")
    
    dataset = version.download(
        model_format="folder",
        location="data/raw/fabricclass_v2",
        overwrite=True
    )
    print("✓ FabricClassv2 downloaded")
except Exception as e:
    print(f"✗ Error: {e}")

print("\n" + "="*60)
print("Downloading Fabric Detection...")
print("="*60)

try:
    project = rf.workspace("fabric-type").project("fabric-detection-gwnmp")
    version = project.version(1)
    print(f"Project: {project.name}")
    
    dataset = version.download(
        model_format="folder",
        location="data/raw/fabric_detection",
        overwrite=True
    )
    print("✓ Fabric Detection downloaded")
except Exception as e:
    print(f"✗ Error: {e}")

print("\nDone!")
