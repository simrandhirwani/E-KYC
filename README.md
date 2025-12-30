
# 🔐 AI-Powered E-KYC Verification System

An automated **Identity Verification Microservice** that uses Computer Vision to detect identity fraud. This system compares a government-issued **ID Card** against a real-time **Selfie** to verify if they belong to the same person, replacing manual KYC processes with AI.

---

## 🚀 Key Features

* **Real-Time Verification:** Instantly processes images and returns a "Match" or "Mismatch" verdict.
* **Deep Learning Face Matching:** Uses **128-dimensional face embeddings** (via dlib) to achieve high-accuracy matching, even with different lighting or angles.
* **Liveness/Face Detection:** Automatically rejects uploads where no face is detected or the image quality is too poor.
* **FastAPI Backend:** Built as a lightweight, high-performance REST API.
* **Responsive Frontend:** A dark-mode, user-friendly interface for testing the API.

---

## 🛠️ Tech Stack

| Component | Technology | Description |
| --- | --- | --- |
| **Backend** | **FastAPI** | High-performance Python framework for serving the AI model. |
| **AI Logic** | **Face_Recognition** | Wraps `dlib` C++ library for state-of-the-art face encoding. |
| **Image Processing** | **OpenCV & NumPy** | Handles image loading, gray-scaling, and byte conversion. |
| **Frontend** | **HTML5 / CSS3 / JS** | Simple client-side interface to upload files and display results. |

---

## 🧠 How It Works (The Logic)

1. **Image Ingestion:** The API receives raw bytes from the ID Card and Selfie uploads.
2. **Preprocessing:** OpenCV decodes the bytes into a NumPy array and converts BGR to RGB color space.
3. **Face Detection:** The system locates the facial landmarks in both images. If no face is found, it throws a "Detection Error."
4. **Encoding:** The face is converted into a **128-d vector (embedding)**. This vector represents the unique features of the face.
5. **Distance Calculation:** The system calculates the Euclidean distance between the two vectors.
* *Distance < 0.5*: **Match Verified** ✅
* *Distance > 0.5*: **Mismatch** ❌



---

## 💻 Installation & Setup

Follow these steps to run the project locally.

### 1. Clone the Repository

```bash
git clone https://github.com/simrandhirwani/E-KYC-System.git
cd E-KYC-System

```

### 2. Create a Virtual Environment

*(Recommended to use Python 3.10 for dlib compatibility)*

```bash
conda create -n kyc python=3.10 -y
conda activate kyc

```

### 3. Install Dependencies

```bash
# Install dlib (Windows/Linux)
conda install -c conda-forge dlib -y

# Install Python libraries
pip install fastapi uvicorn opencv-python-headless face-recognition python-multipart

```

### 4. Run the Backend Server

```bash
uvicorn app:app --reload

```

*The server will start at `http://127.0.0.1:8000*`

### 5. Launch the Frontend

Simply double-click the `index.html` file in the folder, or drag and drop it into your browser.

---

## 📸 API Usage (For Developers)

You can integrate this microservice into any app using the `/verify` endpoint.

**Endpoint:** `POST /verify`

**Request:**

* `id_card`: (File)
* `selfie`: (File)

**Response (JSON):**

```json
{
  "status": "success",
  "verified": true,
  "match_score": "96.4%",
  "message": "Identity Verified Successfully."
}

```

---

## 🔮 Future Improvements

* **Anti-Spoofing:** Add "Liveness Detection" to ensure the selfie isn't just a photo of a photo.
* **OCR Integration:** Use OCR to read the name/DOB from the ID card and match it with user input.
* **Database Integration:** Store verification logs in MongoDB or PostgreSQL.

---

### 👨‍💻 Author

**Simran Dhirwani**

* **Role:** Data Science & AI Enthusiast
