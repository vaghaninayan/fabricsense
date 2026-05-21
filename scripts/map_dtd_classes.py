"""
Map DTD texture classes to our fabric categories
"""
import shutil
from pathlib import Path

# DTD classes that map to our target fabric types
dtd_mapping = {
    'woven': 'Synthetic_Blend',      # Woven synthetic fabrics
    'knitted': 'Synthetic_Blend',     # Knitted synthetics
    'fibrous': 'Polyester',           # Fibrous synthetic look
    'braided': 'Synthetic_Blend',     # Braided materials
    'mesh': 'Synthetic_Blend',        # Mesh fabrics
    'lacelike': 'Silk',               # Delicate lace-like (silk-ish)
    'gauzy': 'Silk',                  # Sheer gauzy fabrics
    'frilly': 'Silk',                 # Frilly delicate fabrics
}

# Count images in each relevant DTD class
dtd_path = Path('data/raw/dtd/images')

print("="*60)
print("DTD Classes Relevant to Our Target Fabrics")
print("="*60)

total_useful = 0
for dtd_class, target_class in dtd_mapping.items():
    class_path = dtd_path / dtd_class
    if class_path.exists():
        count = len(list(class_path.glob('*.jpg')))
        total_useful += count
        print(f"{dtd_class:15s} -> {target_class:20s} : {count:3d} images")

print("="*60)
print(f"Total useful DTD images: {total_useful}")
print("="*60)

print("\nStill missing:")
print("  • Denim (need ~150 images)")
print("  • Towel/Terry cloth (need ~150 images)")
print("  • More Polyester (have ~120 from DTD, need ~30 more)")
print("  • More Silk (have ~240 from DTD, might be enough)")

print("\n" + "="*60)
print("Next: Search Kaggle for Denim and Towel datasets")
print("="*60)
