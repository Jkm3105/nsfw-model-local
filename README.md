# NSFW Image Detection - Local Model

A local implementation of NSFW image detection using the 
Falconsai/nsfw_image_detection model from Hugging Face.

# What is Confidence Score?
Confidence score represents how sure the AI model is that 
the image is NSFW (Not Safe For Work).
- **High confidence (>60%)** → NSFW content detected
- **Low confidence (<60%)** → Safe content

# Tech Stack
- Python 3.10
- Hugging Face Transformers
- PyTorch
- Pillow

# Project Structure
```
nsfw-model/
├── nsfw_image_detection/   # Local model files
│   ├── config.json
│   ├── model.safetensors
│   └── preprocessor_config.json
├── venv/                   # Virtual environment
├── test_model.py           # Test script
└── README.md
```

# Setup Instructions

# 1. Clone this Repository
```bash
git clone <your-repo-url>
cd nsfw-model
```

# 2. Clone the Model
```bash
git lfs install
git clone https://huggingface.co/Falconsai/nsfw_image_detection
```

# 3. Create Virtual Environment
```bash
python -m venv venv
venv\Scripts\activate
```

# 4. Install Dependencies
```bash
pip install transformers torch Pillow
```

# How to Run
```bash
python test_model.py
```

When prompted, enter the full path of an image:
```
Enter image path: C:\Users\YourName\Pictures\test.jpg
```

#  Example Output
```
===== Results =====
Label: normal | Confidence: 87.55%
Label: nsfw   | Confidence: 12.45%

===== Detection =====
NSFW Detected: False
Confidence: 12.45%
```

# Detection Rule

| Confidence | Result |
|------------|--------|
| > 60% | NSFW Detected ⚠️ |
| < 60% | Safe Image ✅ |

# Model Information
- **Model:** Falconsai/nsfw_image_detection
- **Type:** Image Classification
- **Source:** https://huggingface.co/Falconsai/nsfw_image_detection