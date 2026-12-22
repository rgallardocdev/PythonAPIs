import requests
from models.empleado import Empleado

class ServiceEmpleados:

    def __init__(self):
        self.url =  "https://apiejemplos2026a.azurewebsites.net/";

    def loginEmpleado(self, Id, apellido):
        endPoint = f"{self.url}api/AuthEmpleados/Login";

        credenciales = {
            "username": "NEGRO",
            "password": "7698"
        }

        auth_response = requests.post(endPoint, json=credenciales);

        if auth_response.status_code == 200:
            token = auth_response.json().get("response")
            return token;
        else:
            return auth_response.status_code;

    def devolverPerfilJSON(self, token):
        endPoint = f"{self.url}api/EmpleadosAuth/PerfilAuth";

        headers = {
            "Authorization": f"Bearer {token}"
        }
        
        data_response = requests.get(endPoint, headers=headers);
        return(data_response.json())

    def devolverPerfilMODELO(self, token):
        endPoint = f"api/EmpleadosAuth/PerfilAuth";

        headers = {
            "Authorization": f"Bearer {token}"
        }
        
        data_response = requests.get(self.url + endPoint, headers=headers);
        datos_json = data_response.json();
            
        miEmpleado = Empleado();
        
        miEmpleado.idEmpleado = datos_json["idEmpleado"];
        miEmpleado.apellido = datos_json["apellido"];
        miEmpleado.oficio = datos_json["oficio"];
        miEmpleado.idDepartamento = datos_json["idDepartamento"];
            
        return(miEmpleado);
