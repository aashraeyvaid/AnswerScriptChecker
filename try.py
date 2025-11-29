from google.cloud import vision

client = vision.ImageAnnotatorClient()

with open("Answer_Scripts/Sheet1.jpeg", "rb") as f:
    content = f.read()

image = vision.Image(content=content)
response = client.document_text_detection(image=image)

print(response.full_text_annotation.text)
