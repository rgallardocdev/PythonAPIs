import requests;
print(f"Servicio API Departamentos - BUSCAR");
url = "https://apiejemplos2026a.azurewebsites.net/";

idDepartamento = input("Introduzca el ID del departamento: ");

endPoint = f"api/Departamentos/{idDepartamento}";
response = requests.get(f"{url}{endPoint}");

datos = response.json();
print(f"Empleado: {datos['idDepartamento']} - {datos['nombre']} - {datos['localidad']}");

