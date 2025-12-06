from sqlalchemy.orm import Session
from . import models, schemas
import json

def crear_lugar(db: Session, lugar: schemas.LugarCreate):
    lugar_dict = lugar.dict()
    lugar_dict['images'] = json.dumps(lugar_dict['images'])
    if lugar_dict.get('contacto'):
        lugar_dict['contacto'] = json.dumps(lugar_dict['contacto'])
    else:
        lugar_dict['contacto'] = json.dumps({})
    
    # Check if coords provided by frontend
    if lugar.lat is not None and lugar.lng is not None:
        lugar_dict['lat'] = lugar.lat
        lugar_dict['lng'] = lugar.lng
    else:
        # Frontend should use /geocode endpoint to get coordinates
        lugar_dict['lat'] = None
        lugar_dict['lng'] = None

    nuevo = models.Lugar(**lugar_dict)
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)
    
    nuevo.images = json.loads(nuevo.images) if nuevo.images else []
    nuevo.contacto = json.loads(nuevo.contacto) if nuevo.contacto else {}
    return nuevo

def listar_lugares(db: Session):
    lugares_db = db.query(models.Lugar).all()
    for l in lugares_db:
        if l.images:
            try:
                l.images = json.loads(l.images)
            except:
                l.images = []
        else:
            l.images = []
        
        if l.contacto:
            try:
                l.contacto = json.loads(l.contacto)
            except:
                l.contacto = {}
        else:
            l.contacto = {}
    return lugares_db

def obtener_lugar(db: Session, lugar_id: int):
    lugar = db.query(models.Lugar).filter(models.Lugar.id == lugar_id).first()
    if lugar:
         if lugar.images:
            try:
                lugar.images = json.loads(lugar.images)
            except:
                lugar.images = []
         else:
            lugar.images = []
         
         if lugar.contacto:
            try:
                lugar.contacto = json.loads(lugar.contacto)
            except:
                lugar.contacto = {}
         else:
            lugar.contacto = {}
    return lugar

def borrar_lugar(db: Session, lugar_id: int):
    lugar = db.query(models.Lugar).filter(models.Lugar.id == lugar_id).first()
    if lugar:
        db.delete(lugar)
        db.commit()
    return lugar
