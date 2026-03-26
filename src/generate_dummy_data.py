import os
from PIL import Image, ImageDraw

def create_dummy_data(base_dir):
    classes = ['Healthy', 'White Spot', 'Red Spot', 'Tail Rot', 'Fungal']
    colors = [(0, 255, 0), (255, 255, 255), (255, 0, 0), (0, 0, 255), (128, 0, 128)]
    
    for idx, label in enumerate(classes):
        class_dir = os.path.join(base_dir, label)
        os.makedirs(class_dir, exist_ok=True)
        
        for i in range(10):  # 10 images per class
            img = Image.new('RGB', (128, 128), color=(73, 109, 137))
            d = ImageDraw.Draw(img)
            # Add a colored circle to represent the "disease"
            d.ellipse([40, 40, 80, 80], fill=colors[idx])
            img.save(os.path.join(class_dir, f"{label}_{i}.jpg"))

if __name__ == "__main__":
    create_dummy_data('data/raw')
    print("Dummy data created in data/raw")
