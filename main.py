import json
import requests
 
response = requests.get("https://api-colombia.com/api/v1/TouristicAttraction")
 
department = json.loads(response.content)
 
print(department[3]["description"])
 
