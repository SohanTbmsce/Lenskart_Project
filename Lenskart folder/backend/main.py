"""
FastAPI backend for the AI-Powered Visual Product Measurement System.
Handles image uploads and coordinates vision analysis.
"""

import os
import tempfile
import shutil
from typing import List
from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from dotenv import load_dotenv

from .vision_analyzer import VisionAnalyzer
from .schemas import ProductAnalysisResponse, ErrorResponse

# Load environment variables from .env file
load_dotenv()

# Initialize FastAPI app
app = FastAPI(
    title="AI-Powered Visual Product Measurement System",
    description="Analyzes product images to extract visual measurements and attributes",
    version="1.0.0"
)

# Configure CORS to allow frontend requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify exact origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize vision analyzer
try:
    vision_analyzer = VisionAnalyzer()
except ValueError as e:
    print(f"Warning: {e}")
    vision_analyzer = None


@app.get("/")
async def root():
    """Root endpoint - health check."""
    return {
        "status": "online",
        "service": "AI-Powered Visual Product Measurement System",
        "version": "1.0.0"
    }


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    if vision_analyzer is None:
        return JSONResponse(
            status_code=503,
            content={"status": "unhealthy", "error": "Vision analyzer not initialized"}
        )
    return {"status": "healthy"}


@app.post("/analyze", response_model=ProductAnalysisResponse)
async def analyze_product_images(files: List[UploadFile] = File(...)):
    """
    Analyze one or more product images.
    
    Accepts multiple image files and returns a plain English paragraph
    describing the product's visual appearance.
    
    Args:
        files: List of uploaded image files
        
    Returns:
        ProductAnalysisResponse with plain English description
        
    Raises:
        HTTPException: If no files provided, files are invalid, or analysis fails
    """
    if vision_analyzer is None:
        raise HTTPException(
            status_code=503,
            detail="Vision analyzer not initialized. Please set OPENAI_API_KEY environment variable."
        )
    
    if not files or len(files) == 0:
        raise HTTPException(status_code=400, detail="No image files provided")
    
    # Validate file types
    allowed_extensions = {'.jpg', '.jpeg', '.png', '.gif', '.webp'}
    temp_files = []
    
    try:
        # Save uploaded files to temporary directory
        temp_dir = tempfile.mkdtemp()
        image_paths = []
        
        for file in files:
            # Check file extension
            filename = file.filename or "unknown"
            ext = os.path.splitext(filename)[1].lower()
            
            if ext not in allowed_extensions:
                raise HTTPException(
                    status_code=400,
                    detail=f"Invalid file type: {filename}. Allowed types: {', '.join(allowed_extensions)}"
                )
            
            # Save file to temporary directory
            temp_path = os.path.join(temp_dir, filename)
            with open(temp_path, "wb") as f:
                content = await file.read()
                f.write(content)
            
            image_paths.append(temp_path)
            temp_files.append(temp_path)
        
        # Analyze all images and get combined paragraph
        description = vision_analyzer.analyze_multiple_images(image_paths)
        
        if not description or not description.strip():
            raise HTTPException(
                status_code=500,
                detail="Failed to analyze images or received empty description"
            )
        
        # Clean up temporary files
        shutil.rmtree(temp_dir, ignore_errors=True)
        
        # Return response
        return ProductAnalysisResponse(description=description)
        
    except HTTPException:
        # Re-raise HTTP exceptions
        raise
    except Exception as e:
        # Clean up on error
        for temp_file in temp_files:
            try:
                if os.path.exists(temp_file):
                    os.remove(temp_file)
            except:
                pass
        try:
            if os.path.exists(temp_dir):
                shutil.rmtree(temp_dir, ignore_errors=True)
        except:
            pass
        
        raise HTTPException(
            status_code=500,
            detail=f"Analysis failed: {str(e)}"
        )


@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    """Global exception handler for unhandled errors."""
    return JSONResponse(
        status_code=500,
        content={"error": "Internal server error", "detail": str(exc)}
    )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

