from fastapi import FastAPI, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware
import face_recognition
import cv2
import numpy as np

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def load_image_from_bytes(file_bytes):
    nparr = np.frombuffer(file_bytes, np.uint8)
    img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
    return cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

@app.get("/")
def home():
    return {"message": "E-KYC System is Online"}

@app.post("/verify")
async def verify_kyc(id_card: UploadFile = File(...), selfie: UploadFile = File(...)):
    try:
        id_bytes = await id_card.read()
        selfie_bytes = await selfie.read()
        
        id_image = load_image_from_bytes(id_bytes)
        selfie_image = load_image_from_bytes(selfie_bytes)

        # Detect faces
        try:
            id_encodings = face_recognition.face_encodings(id_image)[0]
            selfie_encodings = face_recognition.face_encodings(selfie_image)[0]
        except IndexError:
            return {"status": "failed", "message": "No face detected. Try clearer photos."}

        # Compare
        results = face_recognition.compare_faces([id_encodings], selfie_encodings, tolerance=0.5)
        face_distance = face_recognition.face_distance([id_encodings], selfie_encodings)
        match_score = round((1 - face_distance[0]) * 100, 2)

        return {
            "status": "success",
            "verified": bool(results[0]),
            "match_score": f"{match_score}%",
            "message": "Verified" if results[0] else "Mismatch"
        }

    except Exception as e:
        return {"status": "error", "message": str(e)}