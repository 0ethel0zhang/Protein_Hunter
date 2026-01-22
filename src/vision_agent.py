import os
import json
import time
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

class VisionAgent:
    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("GEMINI_API_KEY not found in environment variables.")
        genai.configure(api_key=api_key)
        # Using Gemini 2.0 Flash as requested
        self.model = genai.GenerativeModel('gemini-2.5-flash') 

    def analyze_deal(self, image_path: str) -> list:
        """
        Sends the image to Gemini 3.0 Flash with the prompt to extract meat/fish items.
        Returns a list of dictionaries.
        """
        print(f"Analyzing {image_path} with Gemini Vision...")
        
        try:
            # Upload the file
            # Note: For large scale, we should use the File API. For single images, we can pass directly if supported,
            # but the standard way for vision in the new SDK often involves uploading to the File API first 
            # or passing the PIL image. Let's use the File API for robustness with Flash.
            
            sample_file = genai.upload_file(path=image_path, display_name="Flyer Screenshot")
            
            # Wait for file to be active (usually instant for images)
            while sample_file.state.name == "PROCESSING":
                time.sleep(1)
                sample_file = genai.get_file(sample_file.name)
                
            if sample_file.state.name == "FAILED":
                raise ValueError("Image processing failed.")

            prompt = (
                "Return a JSON list of fresh meat/fish items and their price per lb. "
                "Ignore processed food. "
                "Format the output as a JSON list of objects with keys: 'item', 'price_per_lb' (number or string), 'unit' (e.g. 'lb', 'each')."
            )

            response = self.model.generate_content([sample_file, prompt])
            
            # extract JSON from response
            text = response.text
            # Basic cleanup if the model creates markdown code blocks
            if "```json" in text:
                text = text.split("```json")[1].split("```")[0]
            elif "```" in text:
                text = text.split("```")[1].split("```")[0]
                
            return json.loads(text.strip())

        except Exception as e:
            print(f"Error analyzing deal: {e}")
            return []
