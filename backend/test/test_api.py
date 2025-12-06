import requests
import json

url = "http://127.0.0.1:8000/lugares/"
headers = {"Content-Type": "application/json"}
data = {
    "nombre": "Museo de Antioquia",
    "categoria": "Museo",
    "descripcion": "Museo en plaza botero",
    "direccion": "Plaza Botero, Medellín",
    "images": ["http://example.com/botero.jpg"]
}

try:
    print(f"Sending POST to {url}...")
    response = requests.post(url, headers=headers, data=json.dumps(data))
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.text}")
    
    if response.status_code == 200:
        res_json = response.json()
        print("GET verification...")
        if res_json['lat'] is not None and res_json['lng'] is not None:
             print(f"SUCCESS: Geocoded to {res_json['lat']}, {res_json['lng']}")
        else:
             print("WARNING: Lat/Lng is None. Geocoding might have failed or address not found.")
             
        lugar_id = res_json['id']
        get_res = requests.get(f"{url}{lugar_id}")
        # print(f"GET Response: {get_res.text}")
except Exception as e:
    print(f"Error: {e}")
