from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware

from utils.image import preprocess_image
from model.predictor import predict

app = FastAPI(title="Pulmonary Disease Detection API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "API is running"}

@app.post("/predict")
async def predict_endpoint(file: UploadFile = File(...)):
    if not file.content_type.startswith("image/"):
        return {"error": "File harus berupa gambar"}
    image_bytes = await file.read()
    image_array = preprocess_image(image_bytes)
    result = predict(image_array)
    return result