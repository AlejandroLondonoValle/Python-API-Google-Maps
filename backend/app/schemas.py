from pydantic import BaseModel, Field
from typing import List, Optional

class Contacto(BaseModel):
    telefono: Optional[str] = Field("", example="+57 300 123 4567", description="Número de contacto oficial.")
    email: Optional[str] = Field("", example="contacto@museo.com", description="Correo electrónico de contacto.")
    sitio_web: Optional[str] = Field("", example="https://www.museoantioquia.co", description="URL del sitio web oficial.")
    facebook: Optional[str] = Field("", example="https://facebook.com/museo", description="Enlace a perfil de Facebook.")
    instagram: Optional[str] = Field("", example="https://instagram.com/museo", description="Enlace a perfil de Instagram.")
    tiktok: Optional[str] = Field("", example="https://tiktok.com/@museo", description="Enlace a perfil de TikTok.")

class LugarBase(BaseModel):
    nombre: str = Field(..., example="Museo de Antioquia", description="Nombre oficial de la fundación o lugar.")
    categoria: str = Field(..., example="ODS 4", description="Categoría basada en los Objetivos de Desarrollo Sostenible (e.g., ODS 4, ODS 11).")
    descripcion: str = Field(..., example="Museo de arte situado en el centro de Medellín...", description="Descripción detallada de la misión y actividades del lugar.")
    direccion: str = Field(..., example="Cl. 52 #52-43, Medellín, Antioquia", description="Dirección física completa para geocodificación.")
    images: List[str] = Field([], example=["https://res.cloudinary.com/.../img1.jpg"], description="Lista de URLs de imágenes alojadas externamente.")
    icono: Optional[str] = Field(None, description="URL de icono personalizado (opcional).")
    contacto: Optional[Contacto] = Field(None, description="Información detallada de contacto y redes sociales.")

class LugarCreate(LugarBase):
    lat: Optional[float] = Field(None, example=6.2518, description="Latitud geográfica (opcional, calculada autom.)")
    lng: Optional[float] = Field(None, example=-75.5636, description="Longitud geográfica (opcional, calculada autom.)")

class Lugar(LugarBase):
    id: int = Field(..., example=1, description="Identificador único en la base de datos.")
    lat: Optional[float] = None
    lng: Optional[float] = None
    
    class Config:
        from_attributes = True
