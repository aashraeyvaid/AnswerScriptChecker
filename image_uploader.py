import cv2
import pytesseract
import os
import matplotlib.pyplot as plt
from google.cloud import vision

def preprocess_image(image_path):
    # Load image
    image = cv2.imread(image_path)

    # Convert to grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    cv2.imshow("Blurred Image", gray)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    os.mkdir("preprocessed_images") if not os.path.exists("preprocessed_images") else None
    preprocessed_path = os.path.join("preprocessed_images", os.path.basename(image_path))
    cv2.imwrite(preprocessed_path, gray)
    return preprocessed_path

def extract_text(image_path):

    # Initialize Google Vision client
    client = vision.ImageAnnotatorClient()

    with open(preprocess_image(image_path), "rb") as f:
        content = f.read()

    image = vision.Image(content=content)
    response = client.document_text_detection(image=image)
    texts = response.text_annotations

    results = []

    for text in texts[1:]:  # skip the first one (it’s the full text)
        word = text.description
        vertices = [(v.x, v.y) for v in text.bounding_poly.vertices]
        results.append({"word": word, "vertices": vertices})

    if response.error.message:
        raise Exception(response.error.message)

    return results

print(preprocess_image("./Answer_Scripts/Sheet1.jpeg"))
print(extract_text("./Answer_Scripts/Sheet1.jpeg"))
