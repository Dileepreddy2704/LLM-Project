from fastapi import FastAPI, File, UploadFile
from fastapi.responses import JSONResponse
import torch
from PIL import Image
from io import BytesIO
from torchvision import transforms
from torchvision.models.resnet import ResNet18_Weights
import os
import requests

# Initialize FastAPI app
app = FastAPI()

# Load pretrained ResNet18 model
image_classifier = torch.hub.load(
    'pytorch/vision:v0.10.0',
    'resnet18',
    weights=ResNet18_Weights.IMAGENET1K_V1
)
image_classifier.eval()

# Load ImageNet class labels
with open("imagenet_classes.txt", "r") as file:
    class_names = [line.strip() for line in file.readlines()]

# Function to create a marketing caption using Groq API
def create_marketing_caption(detected_label):
    # TEMP: Hardcoded for testing
    GROQ_API_KEY = os.getenv("GROQ_API_KEY")

    if not GROQ_API_KEY:
        print(" GROQ_API_KEY not set")
        return None

    headers = {"Authorization": f"Bearer {GROQ_API_KEY}"}
    api_url = "https://api.groq.com/openai/v1/chat/completions"

    message_prompt = f"Write a 2-3 sentence catchy marketing caption for a product that is a '{detected_label}'. Make it exciting and engaging."

    payload = {
        "model": "llama3-8b-8192",
        "messages": [{"role": "user", "content": message_prompt}],
        "temperature": 0.7,
    }

    try:
        response = requests.post(api_url, headers=headers, json=payload)
        print(" Groq API raw response:", response.text)
        data = response.json()

        if "choices" in data:
            return data["choices"][0]["message"]["content"]
        else:
            print(" Groq API error structure:", data)
            return None

    except Exception as api_error:
        print(" Exception from Groq API:", str(api_error))
        return None

# Inference route
@app.post("/detect/")
async def classify_and_caption_image(uploaded_file: UploadFile = File(...)):
    file_bytes = await uploaded_file.read()
    input_image = Image.open(BytesIO(file_bytes)).convert("RGB")

    transform = transforms.Compose([
        transforms.Resize(256),
        transforms.CenterCrop(224),
        transforms.ToTensor(),
        transforms.Normalize(mean=[0.485, 0.456, 0.406],
                             std=[0.229, 0.224, 0.225]),
    ])

    image_tensor = transform(input_image).unsqueeze(0)

    with torch.no_grad():
        prediction_output = image_classifier(image_tensor)

    probabilities = torch.nn.functional.softmax(prediction_output[0], dim=0)
    top5_probs, top5_indices = torch.topk(probabilities, 5)

    top_predictions = {
        class_names[top5_indices[i]]: top5_probs[i].item()
        for i in range(top5_probs.size(0))
    }

    best_label = class_names[top5_indices[0]]
    caption = create_marketing_caption(best_label)

    # Fallback caption if LLM fails
    if not caption:
        caption = f"Explore the amazing features of our new {best_label}! It's designed to impress and built to perform."

    return JSONResponse(content={
        "predicted_classes": top_predictions,
        "marketing_caption": caption
    })
