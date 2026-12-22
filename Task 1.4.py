# Pretrained Text Classification (Hugging Face)
from transformers import pipeline

# Load pretrained sentiment classifier
classifier = pipeline("sentiment-analysis")

result = classifier("I love learning Applied AI with open-source tools!")
print(result)
