"""
Pydantic schemas for child data validation.
"""
from typing import Optional
from pydantic import BaseModel, Field, field_validator


class NinoCreate(BaseModel):
    """Schema for creating a child."""
    identificacion: int = Field(..., gt=0, description="Child's unique identifier")
    nombre: str = Field(..., min_length=1, max_length=100, description="Child's name")
    genero: str = Field(..., description="Child's gender (M/F)")
    
    @field_validator('genero')
    @classmethod
    def validar_genero(cls, v: str) -> str:
        """Valida que el género sea M o F."""
        v = v.upper()
        if v not in ['M', 'F']:
            raise ValueError('Gender must be M or F')
        return v
    
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "identificacion": 105,
                    "nombre": "Maria",
                    "genero": "F"
                }
            ]
        }
    }


class NinoUpdate(BaseModel):
    """Schema for updating a child."""
    nombre: Optional[str] = Field(None, min_length=1, max_length=100, description="New name for the child")
    genero: Optional[str] = Field(None, description="New gender for the child (M/F)")
    
    @field_validator('genero')
    @classmethod
    def validar_genero(cls, v: Optional[str]) -> Optional[str]:
        """Valida que el género sea M o F."""
        if v is not None:
            v = v.upper()
            if v not in ['M', 'F']:
                raise ValueError('Gender must be M or F')
        return v
    
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "nombre": "Maria Jose",
                    "genero": "F"
                }
            ]
        }
    }


class NinoResponse(BaseModel):
    """Schema for a child response."""
    identificacion: int
    nombre: str
    genero: str
    
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "identificacion": 105,
                    "nombre": "Maria",
                    "genero": "F"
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


class NinoListResponse(BaseModel):
    """Schema for a list of children response."""
    total: int = Field(..., description="Total number of children")
    recorrido: str = Field(..., description="Type of tree traversal performed")
    ninos: list[NinoResponse] = Field(..., description="List of children")
    
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "total": 3,
                    "recorrido": "inorden",
                    "ninos": [
                        {"identificacion": 101, "nombre": "Pedro", "genero": "M"},
                        {"identificacion": 103, "nombre": "Carlos", "genero": "M"},
                        {"identificacion": 105, "nombre": "Maria", "genero": "F"}
                    ]
                }
            ]
        }
    }
