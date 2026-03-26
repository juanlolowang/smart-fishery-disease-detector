import os
import argparse
from PIL import Image, ImageEnhance
import numpy as np

def augment_image(image_path, output_dir, prefix, num_versions=5):
    """Simple augmentation: rotation and brightness."""
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    img = Image.open(image_path)
    base_name = os.path.basename(image_path).split('.')[0]
    
    # Save original
    img.save(os.path.join(output_dir, f"{prefix}_{base_name}_orig.jpg"))
    
    for i in range(num_versions):
        # Rotate
        angle = np.random.randint(-30, 30)
        rotated = img.rotate(angle)
        
        # Brightness
        enhancer = ImageEnhance.Brightness(rotated)
        factor = np.random.uniform(0.7, 1.3)
        augmented = enhancer.enhance(factor)
        
        augmented.save(os.path.join(output_dir, f"{prefix}_{base_name}_aug_{i}.jpg"))

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Augment fish disease images.")
    parser.add_argument("--input", required=True, help="Input directory")
    parser.add_argument("--output", required=True, help="Output directory")
    parser.add_argument("--prefix", default="fish", help="Filename prefix")
    
    args = parser.parse_args()
    
    for filename in os.listdir(args.input):
        if filename.lower().endswith(('.png', '.jpg', '.jpeg')):
            augment_image(os.path.join(args.input, filename), args.output, args.prefix)
            print(f"Augmented {filename}")
