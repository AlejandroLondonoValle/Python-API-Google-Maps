from fastapi import APIRouter, Depends, HTTPException, Body
from sqlalchemy.orm import Session
from ..database import SessionLocal
from .. import crud, schemas
import requests
import os
from pydantic import BaseModel

class AddressRequest(BaseModel):
    direccion: str




router = APIRouter(prefix="/lugares", tags=["Lugares"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/geocode", summary="Geocodificar dirección", description="Convierte una dirección en coordenadas (lat/lng) usando Google Maps para mayor precisión.")
def preview_geocode(request: AddressRequest):
    try:
        # Recuperar API Key de variables de entorno
        api_key = os.getenv("GOOGLE_MAPS_API_KEY")
        if not api_key:
            raise HTTPException(status_code=500, detail="Falta configuración del servidor: GOOGLE_MAPS_API_KEY no encontrada")

        direccion = request.direccion
        # Endpoint de Geocoding API de Google Maps
        url = "https://maps.googleapis.com/maps/api/geocode/json"
        
        params = {
            'address': direccion,
            'key': api_key,
            'language': 'es'
        }
        
        response = requests.get(url, params=params)
        data = response.json()

        if response.status_code == 200 and data['status'] == 'OK':
            # Google retorna resultados en orden de relevancia
            mejor_resultado = data['results'][0]
            coords = mejor_resultado['geometry']['location']
            formatted_address = mejor_resultado['formatted_address']
            
            # Tipos de ubicación para inferir "confianza" o precisión
            # ROOFTOP = Preciso
            # GEOMETRIC_CENTER, APPROXIMATE, etc. = Menos preciso
            location_type = mejor_resultado['geometry'].get('location_type', 'UNKNOWN')
            
            return {
                "direccion": formatted_address,
                "lat": coords['lat'],
                "lng": coords['lng'],
                "address": formatted_address,
                "tipo_ubicacion": location_type # Info extra sobre la precisión
            }
        
        # Si no hubo resultados o error en la API
        print(f"Google Maps Geocoding Error/No Results: {data}")
        return {"lat": None, "lng": None, "address": None}

    except Exception as e:
         print(f"Geocoding error: {e}")
         raise HTTPException(status_code=500, detail=str(e))

@router.get("/", response_model=list[schemas.Lugar], summary="Listar todos los lugares", description="Retorna una lista de todas las fundaciones y lugares registrados.")
def obtener_lugares(db: Session = Depends(get_db)):
    return crud.listar_lugares(db)

@router.post("/", response_model=schemas.Lugar, summary="Crear nuevo lugar", description="Registra una nueva fundación o lugar cultural en la base de datos.")
def crear_lugar(lugar: schemas.LugarCreate, db: Session = Depends(get_db)):
    try:
        return crud.crear_lugar(db, lugar)
    except Exception as e:
        print(f"ERROR CREATING LUGAR: {e}")
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/{lugar_id}", response_model=schemas.Lugar, summary="Obtener lugar por ID", description="Retorna los detalles de un lugar específico buscado por su ID interno.")
def get_lugar(lugar_id: int, db: Session = Depends(get_db)):
    l = crud.obtener_lugar(db, lugar_id)
    if not l:
        raise HTTPException(status_code=404, detail="Lugar no encontrado")
    return l

@router.delete("/{lugar_id}", summary="Eliminar lugar", description="Elimina permanentemente un lugar de la base de datos.")
def delete_lugar(lugar_id: int, db: Session = Depends(get_db)):
    l = crud.borrar_lugar(db, lugar_id)
    if not l:
        raise HTTPException(status_code=404, detail="Lugar no encontrado")
    return {"ok": True}
