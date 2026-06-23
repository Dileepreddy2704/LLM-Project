# LLM-Powered Image Classification and Marketing Caption Generator

## Overview

This project is an AI-powered application that combines Computer Vision and Large Language Models (LLMs) to analyze images and generate creative marketing content. Users can upload an image through a Streamlit interface, receive the top image classification predictions from a pretrained ResNet18 model, and generate a marketing caption using the Groq API and Llama 3.

The project demonstrates the integration of Deep Learning, FastAPI, Streamlit, and Generative AI in a real-world application.

---

## Features

- Upload images through an interactive Streamlit interface
- Image classification using pretrained ResNet18
- Displays Top-5 ImageNet predictions with confidence scores
- Generates engaging marketing captions using Llama 3 via Groq API
- FastAPI backend for inference and API communication
- Fallback caption generation when the LLM is unavailable
- Sample image included for testing

---

## Technology Stack

### Frontend
- Streamlit

### Backend
- FastAPI
- PyTorch
- TorchVision
- Requests
- Pillow (PIL)

### AI Models
- ResNet18 (Image Classification)
- Llama 3 (Marketing Caption Generation)

---

## Project Architecture

```text
User Uploads Image
        │
        ▼
Streamlit Frontend
        │
        ▼
FastAPI Backend
        │
        ▼
ResNet18 Model
        │
        ▼
Top-5 Predictions
        │
        ▼
Groq Llama 3 API
        │
        ▼
Marketing Caption
        │
        ▼
Results Displayed to User
```

---

## Project Structure

```text
LLM-Project/
│
├── frontend.py              # Streamlit frontend
├── main.py                  # FastAPI backend
├── imagenet_classes.txt     # ImageNet class labels
├── cat.jpg                  # Sample image for testing
├── README.md
├── .gitignore
└── .env                     # Local environment variables (not uploaded)
```

---

## Installation

### Clone the Repository

```bash
git clone https://github.com/Dileepreddy2704/LLM-Project.git
cd LLM-Project
```

### Create a Virtual Environment

```bash
python -m venv venv
```

### Activate the Environment

Windows:

```bash
venv\Scripts\activate
```

Mac/Linux:

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install fastapi uvicorn streamlit torch torchvision pillow requests python-multipart
```

---

## Environment Variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

---

## Running the Application

### Start FastAPI Backend

```bash
uvicorn main:app --reload
```

Backend URL:

```text
http://127.0.0.1:8000
```

### Start Streamlit Frontend

Open another terminal and run:

```bash
streamlit run frontend.py
```

---

## Example Test

A sample image (`cat.jpg`) is included in the repository for testing.

1. Launch the FastAPI backend.
2. Launch the Streamlit frontend.
3. Upload `cat.jpg`.
4. View the Top-5 image predictions.
5. Generate a marketing caption using Llama 3.

---

## Sample Output

### Top Predictions

```text
Egyptian Cat - 91.8%
Tabby Cat - 4.7%
Tiger Cat - 2.1%
Persian Cat - 0.9%
Siamese Cat - 0.5%
```

### Marketing Caption

```text
Meet the perfect blend of elegance and charm. This stunning feline
captures attention with its unique personality and timeless appeal,
making every moment unforgettable.
```

---

## Future Enhancements

- Support for custom-trained image classification models
- Multiple image uploads
- Multimodal LLM integration
- Cloud deployment using AWS or Azure
- User authentication and history tracking

---

## Author

**Dileep Reddy Gurijala**

GitHub: https://github.com/Dileepreddy2704

---

## License

This project is intended for educational and learning purposes.
