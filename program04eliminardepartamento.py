import requests;
print(f"Servicio API Departamentos - ELIMINAR");
url = "https://apiejemplos2026a.azurewebsites.net/";

idDepartamento = input("Introduzca el ID del departamento: ");

endPoint = f"api/Departamentos/{idDepartamento}";
response = requests.delete(f"{url}{endPoint}");

print(f"\n{response.status_code} - {response.reason}");
