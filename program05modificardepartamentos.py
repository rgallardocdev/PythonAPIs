import requests;
print(f"Servicio API Departamentos - MODIFICAR");
url = "https://apiejemplos2026a.azurewebsites.net/";

idDepartamento = int(input("Introduzca el ID: "));
nombre = input("Introduzca el nombre: ");
localidad = input("Introduzca la localidad: ");

endPoint = f"api/Departamentos";

departamento = {
  "idDepartamento": idDepartamento,
  "nombre": nombre,
  "localidad": localidad
}

response = requests.put(f"{url}{endPoint}", json=departamento);

print(f"\n{response.status_code} - {response.reason}");