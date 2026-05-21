"""
Dataset downloader for FabricSense Phase 1
Downloads existing datasets from Roboflow
"""
import os
from roboflow import Roboflow
from pathlib import Path

def download_datasets(api_key):
    """Download FabricClassv2 and Fabric Detection datasets"""
    
    rf = Roboflow(api_key=api_key)
    
    # Create data directory
    Path("data/raw").mkdir(parents=True, exist_ok=True)
    
    print("\n" + "="*60)
    print("Downloading FabricClassv2...")
    print("="*60)
    try:
        project = rf.workspace("fabric-classification").project("fabricclassv2")
        dataset = project.version(2).download("folder", location="data/raw/fabricclass_v2")
        print("✓ FabricClassv2 downloaded successfully")
    except Exception as e:
        print(f"✗ Error downloading FabricClassv2: {e}")
    
    print("\n" + "="*60)
    print("Downloading Fabric Detection...")
    print("="*60)
    try:
        project = rf.workspace("fabric-type").project("fabric-detection-gwnmp")
        dataset = project.version(1).download("folder", location="data/raw/fabric_detection")
        print("✓ Fabric Detection downloaded successfully")
    except Exception as e:
        print(f"✗ Error downloading Fabric Detection: {e}")

def show_dtd_instructions():
    """Show manual download instructions for DTD dataset"""
    print("\n" + "="*60)
    print("DTD (Describable Textures Dataset)")
    print("="*60)
    print("Manual download required:")
    print("1. Go to: https://www.robots.ox.ac.uk/~vgg/data/dtd/")
    print("2. Download: dtd-r1.0.1.tar.gz")
    print("3. Extract to: data/raw/dtd/")
    print("   OR use: wget + tar commands below")
    print("\nQuick download (run in terminal):")
    print("  cd data/raw")
    print("  wget https://www.robots.ox.ac.uk/~vgg/data/dtd/download/dtd-r1.0.1.tar.gz")
    print("  tar -xzf dtd-r1.0.1.tar.gz")
    print("  mv dtd dtd_full")

if __name__ == "__main__":
    print("="*60)
    print("FabricSense Dataset Downloader - Phase 1 Week 1")
    print("="*60)
    
    print("\nGet your Roboflow API key:")
    print("1. Go to: https://app.roboflow.com/")
    print("2. Sign up/login (free account)")
    print("3. Click your profile → Settings → API")
    print("4. Copy your API key")
    
    api_key = input("\nPaste your Roboflow API key here: ").strip()
    
    if not api_key:
        print("No API key provided. Exiting.")
        exit(1)
    
    download_datasets(api_key)
    show_dtd_instructions()
    
    print("\n" + "="*60)
    print("Dataset download complete!")
    print("Next: Run scripts/organize_datasets.py")
    print("="*60)
