import subprocess
from image_uploader import extract_text
import json

result=extract_text('./Answer_Scripts/Sheet1.jpeg')

def find_mistakes(ocr_results):
    full_text=" ".join([item['word'] for item in ocr_results])

    prompt=f""" 
You are an exam evaluator. The student wrote the following answer:

{full_text} 

Identify which words have spelling errors and which short phrases have grammatical or factual errors.
Return them as a JSON list: ["mistake1", "mistake2"]"""
    
    result = subprocess.run(
        ["ollama", "run", "llama3", prompt],
        capture_output=True, text=True
    )

    try:
        return json.loads(result.stdout)
    except:
        print(result.stdout)
        return []
