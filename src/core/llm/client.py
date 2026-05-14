import os
import google.generativeai as genai
from typing import Optional

class GeminiClient:
    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.getenv("GEMINI_API_KEY")
        if self.api_key:
            genai.configure(api_key=self.api_key)
            self.model = genai.GenerativeModel('gemini-1.5-flash')
        else:
            self.model = None

    def generate_text(self, prompt: str) -> str:
        if not self.model:
            # Mock response for demonstration when API key is missing
            if "FAILED" in prompt:
                return "EXPLANATION: The proposed corridor width of 850mm is below the minimum requirement specified in the regulations. This can impede safe egress and accessibility.\nRECOMMENDATION: Increase the corridor width to at least 900mm (NBC) or 1200mm (UDCPR) to comply with safety standards."
            else:
                return "EXPLANATION: The proposed dimensions meet or exceed the minimum requirements specified in the regulations.\nRECOMMENDATION: Proceed with the current design while ensuring other architectural requirements are also met."
        
        try:
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            return f"Error calling Gemini API: {str(e)}"
