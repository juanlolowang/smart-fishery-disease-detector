import os
import io
from fastapi import FastAPI, UploadFile, File, HTTPException
from PIL import Image
from src.model_sklearn import FishDiseaseModel

app = FastAPI(title="Smart Fishery Disease Detector API")

# Initialize model
MODEL_PATH = "models/fish_model.pkl"
if not os.path.exists(MODEL_PATH):
    # Try to train if not exists (or use a placeholder)
    print("Warning: Model not found at models/fish_model.pkl")
    classifier = FishDiseaseModel()
else:
    classifier = FishDiseaseModel(MODEL_PATH)

@app.get("/")
async def root():
    return {"message": "Welcome to the Fish Disease Detection API"}

@app.post("/predict")
async def predict_disease(file: UploadFile = File(...)):
    if not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="File must be an image")
    
    try:
        contents = await file.read()
        image = Image.open(io.BytesIO(contents)).convert("RGB")
        
        # Save temp image for model preprocessing (skimage.io.imread compatibility)
        temp_path = "temp_upload.jpg"
        image.save(temp_path)
        
        label, confidence = classifier.predict(temp_path)
        
        # Clean up
        if os.path.exists(temp_path):
            os.remove(temp_path)
            
        return {
            "filename": file.filename,
            "prediction": label,
            "confidence": float(confidence),
            "status": "success"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
