from transformers import pipeline
from PIL import Image

classifier = pipeline(
    "image-classification", 
    model="./nsfw_image_detection"
)


image_path = input("Enter image path: ")

image = Image.open(image_path).convert("RGB")
results = classifier(image)

print("Results")
for result in results:
    print(f"Label: {result['label']} | Confidence: {round(result['score'] * 100, 2)}%")

nsfw_score = 0.0
for result in results:
    if result["label"].upper() == "NSFW":
        nsfw_score = result["score"] * 100
        break

print("Detection")
print(f"NSFW Detected: {nsfw_score > 60}")
print(f"Confidence: {round(nsfw_score, 2)}%")