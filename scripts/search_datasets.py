"""
Search for fabric datasets covering our missing classes:
Polyester, Silk, Denim, Towel/Terry, Synthetic Blend
"""

print("="*60)
print("Dataset Search Strategy")
print("="*60)

print("\n1. ROBOFLOW UNIVERSE SEARCH")
print("-" * 60)
searches = [
    ("Polyester fabric", "https://universe.roboflow.com/search?q=polyester+fabric"),
    ("Silk fabric texture", "https://universe.roboflow.com/search?q=silk+fabric"),
    ("Denim fabric", "https://universe.roboflow.com/search?q=denim+fabric"),
    ("Towel terry cloth", "https://universe.roboflow.com/search?q=towel+terry"),
    ("Fabric texture", "https://universe.roboflow.com/search?q=fabric+texture"),
]

for query, url in searches:
    print(f"  • {query:25s} : {url}")

print("\n2. KAGGLE DATASETS")
print("-" * 60)
kaggle_searches = [
    ("Fabric datasets", "https://www.kaggle.com/search?q=fabric+classification"),
    ("Textile textures", "https://www.kaggle.com/search?q=textile+texture"),
    ("Material classification", "https://www.kaggle.com/search?q=material+classification"),
]

for query, url in kaggle_searches:
    print(f"  • {query:25s} : {url}")

print("\n3. SPECIFIC KNOWN DATASETS")
print("-" * 60)
specific = [
    ("DTD (47 texture classes)", "https://www.robots.ox.ac.uk/~vgg/data/dtd/", 
     "Includes: denim, linen, cotton-like textures"),
    
    ("Materials in Context", "http://opensurfaces.cs.cornell.edu/publications/minc/",
     "Fabric/cloth category with 23k images"),
    
    ("FashionMNIST texture", "https://github.com/zalandoresearch/fashion-mnist",
     "Not ideal but has clothing items"),
]

for name, url, note in specific:
    print(f"  • {name}")
    print(f"    URL: {url}")
    print(f"    Note: {note}\n")

print("\n4. AUTOMATED SEARCH COMMANDS")
print("-" * 60)
print("Install Kaggle CLI and search:")
print("  pip install kaggle")
print("  kaggle datasets list -s 'fabric classification'")
print("  kaggle datasets list -s 'textile texture'")

print("\n" + "="*60)
print("ACTION PLAN:")
print("="*60)
print("1. Open the Roboflow Universe links above in browser")
print("2. Look for datasets with our missing classes")
print("3. Download as 'Folder Structure' format")
print("4. Or: Set up Kaggle CLI and search programmatically")
print("5. Or: Download DTD (most reliable, 600MB)")
print("\nWhich approach do you want to try first?")
print("="*60)
