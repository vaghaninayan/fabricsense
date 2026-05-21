"""
Organize all downloaded datasets into our 8-class structure
Handles nested folder structures
"""
import shutil
from pathlib import Path
import random
from collections import defaultdict

random.seed(42)

CLASS_MAPPING = {
    'Cotton': ['Cotton', 'train/Cotton', 'valid/Cotton', 'test/Cotton'],
    'Polyester': ['Polyester', 'Nylon'],
    'Wool': ['Wool', 'train/Wool', 'valid/Wool', 'test/Wool', 'Acrylic', 'Fleece'],
    'Silk': ['Silk', 'Satin'],
    'Linen': ['Linen', 'train/Linen', 'valid/Linen', 'test/Linen'],
    'Denim': ['Denim', 'Corduroy'],
    'Towel': ['Terrycloth', 'Chenille'],
    'Synthetic_Blend': ['Blended', 'Viscose', 'Crepe']
}

def collect_images(source_dirs, base_path='data/raw'):
    """Collect all images, handling nested folders"""
    images = []
    base = Path(base_path)
    
    for src_dir in source_dirs:
        src_path = base / src_dir
        if not src_path.exists():
            continue
        
        # Recursively find all image files
        for ext in ['*.jpg', '*.png', '*.JPG', '*.PNG', '*.jpeg', '*.JPEG']:
            images.extend(src_path.rglob(ext))
    
    return list(set(images))  # Remove duplicates

def split_data(images, train_ratio=0.70, val_ratio=0.15):
    """Split images into train/val/test"""
    random.shuffle(images)
    n = len(images)
    train_end = int(n * train_ratio)
    val_end = train_end + int(n * val_ratio)
    
    return {
        'train': images[:train_end],
        'valid': images[train_end:val_end],
        'test': images[val_end:]
    }

def organize_dataset():
    print("="*60)
    print("Organizing FabricSense Dataset")
    print("="*60)
    
    output_base = Path('data/processed')
    
    # Clean old data
    if output_base.exists():
        print("Removing old processed data...")
        shutil.rmtree(output_base)
    
    # Create structure
    for split in ['train', 'valid', 'test']:
        for class_name in CLASS_MAPPING.keys():
            (output_base / split / class_name).mkdir(parents=True, exist_ok=True)
    
    stats = defaultdict(lambda: defaultdict(int))
    
    for target_class, source_dirs in CLASS_MAPPING.items():
        print(f"\nProcessing: {target_class}")
        print(f"  Sources: {', '.join(source_dirs)}")
        
        images = collect_images(source_dirs)
        print(f"  Found: {len(images)} images")
        
        if len(images) == 0:
            print(f"  WARNING: No images found!")
            continue
        
        splits = split_data(images)
        
        for split_name, split_images in splits.items():
            dest_dir = output_base / split_name / target_class
            
            for idx, img_path in enumerate(split_images):
                ext = img_path.suffix
                new_name = f"{target_class}_{idx:06d}{ext}"
                dest_path = dest_dir / new_name
                shutil.copy2(img_path, dest_path)
            
            stats[target_class][split_name] = len(split_images)
        
        print(f"  Split: train={stats[target_class]['train']}, "
              f"valid={stats[target_class]['valid']}, "
              f"test={stats[target_class]['test']}")
    
    # Summary
    print("\n" + "="*60)
    print("Dataset Organization Complete!")
    print("="*60)
    print(f"\n{'Class':<20} {'Train':>8} {'Valid':>8} {'Test':>8} {'Total':>8}")
    print("-" * 60)
    
    grand_total = {'train': 0, 'valid': 0, 'test': 0}
    
    for class_name in sorted(CLASS_MAPPING.keys()):
        train = stats[class_name]['train']
        valid = stats[class_name]['valid']
        test = stats[class_name]['test']
        total = train + valid + test
        
        grand_total['train'] += train
        grand_total['valid'] += valid
        grand_total['test'] += test
        
        print(f"{class_name:<20} {train:>8} {valid:>8} {test:>8} {total:>8}")
    
    print("-" * 60)
    print(f"{'TOTAL':<20} {grand_total['train']:>8} {grand_total['valid']:>8} "
          f"{grand_total['test']:>8} {sum(grand_total.values()):>8}")
    print("="*60)
    
    print("\nDataset ready: data/processed/")

if __name__ == "__main__":
    organize_dataset()
