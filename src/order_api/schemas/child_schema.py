"""
Pydantic schemas for child data validation.
"""
from typing import Optional
from pydantic import BaseModel, Field, field_validator


class ChildCreate(BaseModel):
    """Schema for creating a child."""
    identification: int = Field(..., gt=0, description="Child's unique identifier")
    name: str = Field(..., min_length=1, max_length=100, description="Child's name")
    gender: str = Field(..., description="Child's gender (M/F)")
    city: str = Field(..., min_length=1, max_length=100, description="Child's city")
    
    @field_validator('gender')
    @classmethod
    def validate_gender(cls, v: str) -> str:
        """Validates that gender is M or F."""
        v = v.upper()
        if v not in ['M', 'F']:
            raise ValueError('Gender must be M or F')
        return v
    
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "identification": 105,
                    "name": "Maria",
                    "gender": "F",
                    "city": "Bogota"
                }
            ]
        }
    }


class ChildUpdate(BaseModel):
    """Schema for updating a child."""
    name: Optional[str] = Field(None, min_length=1, max_length=100, description="New name for the child")
    gender: Optional[str] = Field(None, description="New gender for the child (M/F)")
    city: Optional[str] = Field(None, min_length=1, max_length=100, description="New city for the child")
    
    @field_validator('gender')
    @classmethod
    def validate_gender(cls, v: Optional[str]) -> Optional[str]:
        """Validates that gender is M or F."""
        if v is not None:
            v = v.upper()
            if v not in ['M', 'F']:
                raise ValueError('Gender must be M or F')
        return v
    
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "name": "Maria Jose",
                    "gender": "F",
                    "city": "Medellin"
                }
            ]
        }
    }


class ChildResponse(BaseModel):
    """Schema for a child response."""
    identification: int
    name: str
    gender: str
    city: str
    
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "identification": 105,
                    "name": "Maria",
                    "gender": "F",
                    "city": "Bogota"
                }
            ]
        }
    }


class MessageResponse(BaseModel):
    """Schema for message responses."""
    success: bool
    message: str
    
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "success": True,
                    "message": "Operation successful"
                }
            ]
        }
    }


class ChildListResponse(BaseModel):
    """Schema for a list of children response."""
    total: int = Field(..., description="Total number of children")
    traversal: str = Field(..., description="Type of tree traversal performed")
    children: list[ChildResponse] = Field(..., description="List of children")
    
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "total": 3,
                    "traversal": "inorder",
                    "children": [
                        {"identification": 101, "name": "Pedro", "gender": "M", "city": "Bogota"},
                        {"identification": 103, "name": "Carlos", "gender": "M", "city": "Cali"},
                        {"identification": 105, "name": "Maria", "gender": "F", "city": "Medellin"}
                    ]
                }
            ]
        }
    }


class GenderCount(BaseModel):
    """Schema for gender count."""
    male: int = Field(..., description="Number of male children")
    female: int = Field(..., description="Number of female children")


class CityGenderReport(BaseModel):
    """Schema for city and gender report."""
    city: str = Field(..., description="City name")
    gender: GenderCount = Field(..., description="Gender count")
    total: int = Field(..., description="Total children in the city")
    
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "city": "Bogota",
                    "gender": {
                        "male": 3,
                        "female": 4
                    },
                    "total": 7
                }
            ]
        }
    }
