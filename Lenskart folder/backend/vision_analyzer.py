"""
Vision analyzer module for processing product images using a vision-capable LLM.
Analyzes visual properties and returns plain English paragraph descriptions.
"""

import base64
import os
from typing import List, Optional
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


class VisionAnalyzer:
    """
    Analyzes product images using a vision-capable LLM.
    Returns plain English paragraph descriptions of visual appearance.
    """
    
    def __init__(self, api_key: Optional[str] = None):
        """
        Initialize the vision analyzer.
        
        Args:
            api_key: OpenAI API key. If None, reads from OPENAI_API_KEY environment variable.
        """
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        if not self.api_key:
            raise ValueError(
                "OpenAI API key not provided. Set OPENAI_API_KEY environment variable "
                "or pass api_key parameter."
            )
        self.client = OpenAI(api_key=self.api_key)
        self.model = "gpt-4o"  # Using GPT-4o which has vision capabilities
    
    def _encode_image_to_base64(self, image_path: str) -> str:
        """
        Encode an image file to base64 string.
        
        Args:
            image_path: Path to the image file
            
        Returns:
            Base64 encoded string of the image
        """
        with open(image_path, "rb") as image_file:
            return base64.b64encode(image_file.read()).decode('utf-8')
    
    def _get_image_mime_type(self, image_path: str) -> str:
        """
        Determine MIME type based on file extension.
        
        Args:
            image_path: Path to the image file
            
        Returns:
            MIME type string
        """
        ext = os.path.splitext(image_path)[1].lower()
        mime_types = {
            '.jpg': 'image/jpeg',
            '.jpeg': 'image/jpeg',
            '.png': 'image/png',
            '.gif': 'image/gif',
            '.webp': 'image/webp'
        }
        return mime_types.get(ext, 'image/jpeg')
    
    def _create_analysis_prompt(self) -> str:
        """
        Create the prompt for vision analysis.
        This prompt strictly instructs the model to analyze only visible properties and return a paragraph.
        
        Returns:
            Prompt string for the vision model
        """
        return """Analyze ONLY what is visible in the image. Do NOT infer intent, brand, or usage.

Describe the product's visual appearance in a single, well-written paragraph. Include:
- Visible colors, materials, and textures
- Shape and size impression
- Overall visual style and design characteristics

Do NOT infer brand, purpose, or usage.
Do NOT infer gender, user type, or intent unless visually obvious.
Do NOT mention scores, ratings, or measurements.
Use neutral, descriptive language.
If something is unclear, omit it rather than guessing.

Return ONLY the paragraph text. Do NOT return JSON. Do NOT use bullet points. Do NOT use numbers. Write a single flowing paragraph."""
    
    def analyze_image(self, image_path: str) -> str:
        """
        Analyze a single product image.
        
        Args:
            image_path: Path to the image file to analyze
            
        Returns:
            Plain English paragraph describing the visual appearance
            
        Raises:
            FileNotFoundError: If image file doesn't exist
            ValueError: If analysis fails
        """
        if not os.path.exists(image_path):
            raise FileNotFoundError(f"Image file not found: {image_path}")
        
        # Encode image to base64
        base64_image = self._encode_image_to_base64(image_path)
        mime_type = self._get_image_mime_type(image_path)
        
        # Prepare the prompt
        prompt = self._create_analysis_prompt()
        
        try:
            # Call OpenAI Vision API
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "user",
                        "content": [
                            {
                                "type": "text",
                                "text": prompt
                            },
                            {
                                "type": "image_url",
                                "image_url": {
                                    "url": f"data:{mime_type};base64,{base64_image}"
                                }
                            }
                        ]
                    }
                ],
                temperature=0.1  # Low temperature for consistent analysis
            )
            
            # Extract paragraph text
            paragraph = response.choices[0].message.content.strip()
            
            return paragraph
            
        except Exception as e:
            raise ValueError(f"Vision analysis failed: {str(e)}")
    
    def analyze_multiple_images(self, image_paths: List[str]) -> str:
        """
        Analyze multiple product images and combine into a single paragraph.
        
        Args:
            image_paths: List of paths to image files
            
        Returns:
            Combined plain English paragraph describing the visual appearance
            
        Raises:
            ValueError: If all images fail to analyze
        """
        if not image_paths:
            raise ValueError("No image paths provided")
        
        paragraphs = []
        errors = []
        
        for image_path in image_paths:
            try:
                paragraph = self.analyze_image(image_path)
                if paragraph and paragraph.strip():
                    paragraphs.append(paragraph)
            except Exception as e:
                # Log error but continue with other images
                error_msg = f"Error analyzing {os.path.basename(image_path)}: {str(e)}"
                print(error_msg)
                errors.append(error_msg)
        
        if not paragraphs:
            if errors:
                raise ValueError(f"Failed to analyze all images. Errors: {'; '.join(errors)}")
            return "No images could be analyzed."
        
        # Combine paragraphs into a single flowing paragraph
        if len(paragraphs) == 1:
            return paragraphs[0]
        else:
            # Combine multiple descriptions into one paragraph
            combined = " ".join(paragraphs)
            return combined

