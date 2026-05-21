"""
Dataset inventory - count and analyze what we have
"""
import os
from pathlib import Path
from collections import defaultdict

def count_images(base_path):
    """Count images in train/valid/test splits"""
    splits = ['train', 'valid', 'test']
    inventory = defaultdict(lambda: defaultdict(int))
    
    for split in splits:
        split_path = Path(base_path) / split
        if not split_path.exists():
            continue
            
        for class_dir in split_path.iterdir():
            if class_dir.is_dir():
                # Count jpg and png files
                jpg_count = len(list(class_dir.glob('*.jpg')))
                png_count = len(list(class_dir.glob('*.png')))
                total = jpg_count + png_count
                inventory[class_dir.name][split] = total
    
    return inventory

# FabricClassv2 inventory
print("="*60)
print("FabricClassv2 Dataset Inventory")
print("="*60)

inv = count_images('data/raw')

total_images = 0
for class_name in sorted(inv.keys()):
    train = inv[class_name].get('train', 0)
    valid = inv[class_name].get('valid', 0)
    test = inv[class_name].get('test', 0)
    total = train + valid + test
    total_images += total
    print(f"{class_name:20s} | Train: {train:4d} | Valid: {valid:4d} | Test: {test:4d} | Total: {total:4d}")

print("="*60)
print(f"Total images: {total_images}")
print("="*60)

# Target classes
print("\nTarget Classes for MVP (8 total):")
print("-" * 60)
target_classes = {
    'Cotton': '✓ Have (1387 train)',
    'Linen': '✓ Have (1433 train)',
    'Wool': '✓ Have (1383 train)',
    'Polyester': '✗ Need to collect',
    'Silk': '✗ Need to collect',
    'Denim': '✗ Need to collect',
    'Towel': '✗ Need to collect',
    'Synthetic Blend': '✗ Need to collect'
}

for class_name, status in target_classes.items():
    print(f"  {class_name:20s} : {status}")

print("\n" + "="*60)
print("Next Steps:")
print("="*60)
print("1. Search for additional datasets with missing classes")
print("2. Start manual collection (wardrobe, stores, Mittoo)")
print("3. Download DTD and filter relevant textures")
print("="*60)
