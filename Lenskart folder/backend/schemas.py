"""
Data schemas for the AI-Powered Visual Product Measurement System.
Defines the structure of input and output data.
"""

from typing import Optional
from pydantic import BaseModel, Field


class ProductAnalysisRequest(BaseModel):
    """Request model for product analysis."""
    pass  # Images are sent as multipart/form-data, not JSON


class ProductAnalysisResponse(BaseModel):
    """Response model containing plain English description."""
    description: str = Field(..., description="Plain English paragraph describing the product's visual appearance")


class ErrorResponse(BaseModel):
    """Error response model."""
    error: str = Field(..., description="Error message")
    detail: Optional[str] = Field(None, description="Additional error details")

