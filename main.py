from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import joblib
import numpy as np

app = FastAPI()

# Mengizinkan aplikasi mobile Expo untuk mengakses API ini
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Memuat model ML yang sudah lo pindahin tadi
model = joblib.load('posture_model.pkl')

# Format data yang akan diterima dari HP lo
class PostureData(BaseModel):
    neck_angle: float
    torso_angle: float

@app.post("/predict")
def predict_posture(data: PostureData):
    # Mengubah data input dari HP menjadi array untuk dibaca model ML
    features = np.array([[data.neck_angle, data.torso_angle]])

    # Melakukan prediksi (0 = Baik, 1 = Buruk)
    prediction = model.predict(features)

    status = "Postur Buruk (Membungkuk)" if prediction[0] == 1 else "Postur Baik (Ergonomis)"

    return {
        "status": status,
        "neck_angle": data.neck_angle,
        "torso_angle": data.torso_angle
    }