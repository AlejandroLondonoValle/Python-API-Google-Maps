# 🗺️ Mi Mapa Cultural - Backend API

API RESTful para la gestión de fundaciones culturales y lugares de interés en Medellín, Colombia. Sistema diseñado para mapear y catalogar espacios culturales alineados con los Objetivos de Desarrollo Sostenible (ODS).

---

## 📋 Descripción del Backend

Este backend proporciona una API completa para:

- **Gestión de Lugares Culturales**: CRUD completo para fundaciones, museos, teatros y espacios culturales
- **Geocodificación Precisa**: Integración con Google Maps Geocoding API para convertir direcciones en coordenadas exactas
- **Categorización por ODS**: Clasificación de lugares según los Objetivos de Desarrollo Sostenible
- **Base de Datos MySQL**: Persistencia de datos en MySQL (Clever Cloud)
- **Documentación Interactiva**: Swagger UI y ReDoc integrados

### 🛠️ Tecnologías Utilizadas

- **Framework**: FastAPI 
- **Base de Datos**: MySQL 8.4 (Clever Cloud)
- **ORM**: SQLAlchemy
- **Validación**: Pydantic
- **Geocodificación**: Google Maps Geocoding API
- **CORS**: Habilitado para integración con frontend

---

## ⚙️ Requisitos Previos

Antes de comenzar, asegúrate de tener instalado:

- **Python 3.8+** ([Descargar](https://www.python.org/downloads/))
- **pip** (incluido con Python)
- **Git** (opcional, para clonar el repositorio)
- **Google Maps API Key** con Geocoding API habilitada

---

## 🚀 Instalación Paso a Paso

### 1. Clonar o Descargar el Proyecto

```bash
git clone <URL_DEL_REPOSITORIO>
cd mi_mapa_cultural
```

### 2. Navegar al Directorio del Backend

```bash
cd backend
```

### 3. Crear un Entorno Virtual (Recomendado)

**En Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**En macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 4. Instalar Dependencias

```bash
pip install -r requirements.txt
```

Las dependencias incluyen:
- `fastapi` - Framework web
- `uvicorn` - Servidor ASGI
- `sqlalchemy` - ORM
- `pydantic` - Validación de datos
- `mysql-connector-python` - Conector MySQL
- `python-dotenv` - Gestión de variables de entorno
- `requests` - Cliente HTTP para Google Maps API

### 5. Configurar Variables de Entorno

Copia el archivo de ejemplo y configúralo:

```bash
copy .env.example .env
```

Edita el archivo `.env` con tus credenciales:

```env
# Configuración de MySQL (Clever Cloud u otro proveedor)
MYSQL_ADDON_DB="nombre_base_datos"
MYSQL_ADDON_HOST="host.mysql.com"
MYSQL_ADDON_PASSWORD="tu_password"
MYSQL_ADDON_PORT="3306"
MYSQL_ADDON_URI="mysql://usuario:password@host:3306/database"
MYSQL_ADDON_USER="usuario"
MYSQL_ADDON_VERSION="8.4"

# API Key de Google Maps (REQUERIDO para geocodificación)
GOOGLE_MAPS_API_KEY="tu_google_maps_api_key_aqui"
```

#### 📌 Cómo Obtener Google Maps API Key

1. Ve a [Google Cloud Console](https://console.cloud.google.com/)
2. Crea un nuevo proyecto o selecciona uno existente
3. Habilita la **Geocoding API**
4. Ve a **Credenciales** → **Crear credenciales** → **Clave de API**
5. Copia la clave generada y pégala en tu archivo `.env`

---

## ▶️ Ejecutar el Servidor

Una vez configurado todo, inicia el servidor:

```bash
python -m uvicorn app.main:app --reload
```

El servidor estará disponible en:
- **API Base**: http://localhost:8000
- **Documentación Swagger**: http://localhost:8000/docs
- **Documentación ReDoc**: http://localhost:8000/redoc

---

## 📚 Endpoints Disponibles

### 🏛️ Gestión de Lugares

#### **GET** `/lugares/`
Lista todos los lugares culturales registrados.

**Respuesta:**
```json
[
  {
    "id": 1,
    "nombre": "Museo de Antioquia",
    "categoria": "ODS 4",
    "descripcion": "Museo de arte en el centro de Medellín",
    "direccion": "Cl. 52 #52-43, Medellín",
    "lat": 6.2518,
    "lng": -75.5636,
    "images": ["https://ejemplo.com/img1.jpg"],
    "icono": null,
    "contacto": {
      "telefono": "+57 300 123 4567",
      "email": "contacto@museo.com",
      "sitio_web": "https://www.museoantioquia.co"
    }
  }
]
```

#### **POST** `/lugares/`
Crea un nuevo lugar cultural.

**Body:**
```json
{
  "nombre": "Teatro Pablo Tobón Uribe",
  "categoria": "ODS 11",
  "descripcion": "Teatro principal de Medellín",
  "direccion": "Cra. 40 #51-24, Medellín",
  "lat": 6.2442,
  "lng": -75.5742,
  "images": ["https://ejemplo.com/teatro.jpg"],
  "contacto": {
    "telefono": "+57 4 239 7500",
    "email": "info@teatropablotobon.com"
  }
}
```

#### **GET** `/lugares/{lugar_id}`
Obtiene un lugar específico por ID.

#### **DELETE** `/lugares/{lugar_id}`
Elimina un lugar permanentemente.

---

### 🌍 Geocodificación

#### **POST** `/lugares/geocode`
Convierte una dirección en coordenadas geográficas usando Google Maps.

**Body:**
```json
{
  "direccion": "Carrera 7 #32-16, Bogotá"
}
```

**Respuesta:**
```json
{
  "direccion": "Cra. 7 #32-16, Bogotá, Colombia",
  "lat": 4.6097102,
  "lng": -74.072092,
  "address": "Cra. 7 #32-16, Bogotá, Colombia",
  "tipo_ubicacion": "ROOFTOP"
}
```

**Tipos de Ubicación:**
- `ROOFTOP`: Coordenada exacta (máxima precisión)
- `GEOMETRIC_CENTER`: Centro geométrico de una ubicación
- `APPROXIMATE`: Aproximación (menor precisión)

---

## 📁 Estructura del Proyecto

```
backend/
├── app/
│   ├── __init__.py
│   ├── main.py              # Punto de entrada de la aplicación
│   ├── database.py          # Configuración de base de datos
│   ├── models.py            # Modelos SQLAlchemy
│   ├── schemas.py           # Esquemas Pydantic
│   ├── crud.py              # Operaciones de base de datos
│   └── routers/
│       └── lugares.py       # Endpoints de lugares
├── requirements.txt         # Dependencias del proyecto
├── .env                     # Variables de entorno (NO subir a Git)
└── .env.example            # Plantilla de variables de entorno
```

---

## 💡 Ejemplos de Uso

### Ejemplo con cURL

**Crear un lugar:**
```bash
curl -X POST "http://localhost:8000/lugares/" \
  -H "Content-Type: application/json" \
  -d '{
    "nombre": "Casa Museo Pedro Nel Gómez",
    "categoria": "ODS 4",
    "descripcion": "Casa museo del maestro Pedro Nel Gómez",
    "direccion": "Cra. 51B #85-24, Medellín",
    "images": []
  }'
```

**Geocodificar una dirección:**
```bash
curl -X POST "http://localhost:8000/lugares/geocode" \
  -H "Content-Type: application/json" \
  -d '{"direccion": "Parque Explora, Medellín"}'
```

### Ejemplo con Python

```python
import requests

# Geocodificar
response = requests.post(
    "http://localhost:8000/lugares/geocode",
    json={"direccion": "Jardín Botánico de Medellín"}
)
coords = response.json()
print(f"Lat: {coords['lat']}, Lng: {coords['lng']}")

# Crear lugar con coordenadas
lugar = {
    "nombre": "Jardín Botánico",
    "categoria": "ODS 15",
    "descripcion": "Jardín botánico de Medellín",
    "direccion": "Cl. 73 #51d-14, Medellín",
    "lat": coords['lat'],
    "lng": coords['lng'],
    "images": []
}

response = requests.post("http://localhost:8000/lugares/", json=lugar)
print(response.json())
```

---

## 🔧 Solución de Problemas

### Error: "GOOGLE_MAPS_API_KEY no encontrada"
- Verifica que el archivo `.env` existe en el directorio `backend/`
- Confirma que la variable `GOOGLE_MAPS_API_KEY` está configurada
- Reinicia el servidor después de modificar `.env`

### Error de conexión a MySQL
- Verifica las credenciales en `.env`
- Confirma que el servidor MySQL está accesible
- Revisa que el puerto 3306 no esté bloqueado por firewall

### El servidor no inicia
- Asegúrate de estar en el entorno virtual activado
- Verifica que todas las dependencias estén instaladas: `pip install -r requirements.txt`
- Revisa los logs para identificar el error específico

---

## 📝 Notas Importantes

- **Seguridad**: Nunca subas el archivo `.env` a repositorios públicos
- **API Key**: Google Maps ofrece $200 USD de crédito mensual gratuito
- **CORS**: Actualmente configurado para aceptar todas las origins (`*`). En producción, especifica los dominios permitidos
- **Base de Datos**: Las tablas se crean automáticamente al iniciar la aplicación

---

## 📞 Contacto

Para soporte o consultas sobre el backend:
- **Email**: backend@mimapacultural.com
- **Documentación API**: http://localhost:8000/docs

---

## 📄 Licencia

Este proyecto es parte de un hackathon de 24 horas para mapeo cultural en Medellín.
