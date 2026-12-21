import requests;
print(f"Servicio API Departamentos");
url = "https://apiejemplos2026a.azurewebsites.net/";
endPoint = "api/Departamentos";
response = requests.get(f"{url}{endPoint}");

datos = response.json();
print(datos);

for dpto in datos:
    print(f"{dpto['idDepartamento']} - {dpto['nombre']} - {dpto['localidad']}");

