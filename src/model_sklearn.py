import os
import joblib
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from skimage.io import imread
from skimage.transform import resize

class FishDiseaseModel:
    def __init__(self, model_path=None):
        if model_path and os.path.exists(model_path):
            self.model = joblib.load(model_path)
        else:
            self.model = RandomForestClassifier(n_estimators=100)
        self.classes = ['Healthy', 'White Spot', 'Red Spot', 'Tail Rot', 'Fungal']

    def preprocess(self, image_path):
        img = imread(image_path)
        img_resized = resize(img, (64, 64, 3))
        return img_resized.flatten()

    def train(self, data_dir, save_path):
        X = []
        y = []
        # In a real scenario, we'd loop through subdirectories as classes
        # For now, we expect data/processed/class_name/*.jpg
        for idx, label in enumerate(self.classes):
            class_dir = os.path.join(data_dir, label)
            if not os.path.exists(class_dir):
                continue
            for img_name in os.listdir(class_dir):
                if img_name.lower().endswith(('.jpg', '.png')):
                    X.append(self.preprocess(os.path.join(class_dir, img_name)))
                    y.append(idx)
        
        if len(X) == 0:
            print("No data found for training.")
            return
            
        X = np.array(X)
        y = np.array(y)
        
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)
        self.model.fit(X_train, y_train)
        
        score = self.model.score(X_test, y_test)
        print(f"Model trained with accuracy: {score:.2f}")
        joblib.dump(self.model, save_path)

    def predict(self, image_path):
        features = self.preprocess(image_path).reshape(1, -1)
        prob = self.model.predict_proba(features)[0]
        idx = np.argmax(prob)
        return self.classes[idx], prob[idx]

if __name__ == "__main__":
    # For testing, we'll create some dummy data if it doesn't exist
    model = FishDiseaseModel()
    # model.train('data/processed', 'models/fish_model.pkl')
