from sqlalchemy import Column, Integer, String, Text, Float
from .database import Base

class Lugar(Base):
    __tablename__ = "lugares"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(255), index=True)
    categoria = Column(String(100))
    descripcion = Column(Text)
    direccion = Column(String(255))
    images = Column(Text)       # JSON array of Cloudinary URLs
    lat = Column(Float, nullable=True)
    lng = Column(Float, nullable=True)
    icono = Column(String(255))
    contacto = Column(Text) # JSON string for contact info
