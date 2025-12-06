import requests
import json

url = "http://127.0.0.1:8000/lugares/"
headers = {"Content-Type": "application/json"}
# Test case: Address says 'Bogota' but we force coords of 'Medellin'
data = {
    "nombre": "Test Manual Location",
    "categoria": "Prueba",
    "descripcion": "Testing manual override",
    "direccion": "Bogotá, Colombia", 
    "images": [],
    "lat": 6.2442, 
    "lng": -75.5812
}

try:
    print(f"Sending POST to {url}...")
    response = requests.post(url, headers=headers, data=json.dumps(data))
    print(f"Status Code: {response.status_code}")
    
    if response.status_code == 200:
        res_json = response.json()
        print(f"Created: {res_json['lat']}, {res_json['lng']}")
        
        # Check if it kept the manual coords (Medellin) or geocoded the address (Bogota ~4.71)
        if abs(res_json['lat'] - 6.2442) < 0.01:
            print("SUCCESS: Used manual coordinates.")
        else:
            print(f"FAILURE: Auto-geocoded to {res_json['lat']} instead of using manual input.")
except Exception as e:
    print(f"Error: {e}")
