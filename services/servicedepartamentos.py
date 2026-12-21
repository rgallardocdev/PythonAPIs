import requests
from models.departamento import Departamento

class ServiceDepartamentos:
    def __init__(self):
        self.url =  "https://apiejemplos2026a.azurewebsites.net/";

    def saludo(self):
        return "\nBienvenido al servicio CRUD de departamentos con APIs";

    def todosDepartamentos(self):
        endPoint = "api/Departamentos";
        response = requests.get(f"{self.url}{endPoint}");
        if(response.status_code == 200):
            datos = response.json();
            listaDptos = [];

            for dpto in datos:
                miDepartamento = Departamento();
                miDepartamento.numero = dpto['idDepartamento'];
                miDepartamento.nombre = dpto['nombre'];
                miDepartamento.localidad = dpto['localidad'];
                listaDptos.append(miDepartamento);
            return listaDptos;
        else:
            return None;

    def buscarDepartamento(self, idDepartamento):
        endPoint = f"api/Departamentos/{idDepartamento}";
        response = requests.get(f"{self.url}{endPoint}");
        datos = response.json();
        miDepartamento = Departamento();
        miDepartamento.numero = datos['idDepartamento'];
        miDepartamento.nombre = datos['nombre'];
        miDepartamento.localidad = datos['localidad'];
        return miDepartamento;

    def eliminarDepartamento(self, idDepartamento):

        endPoint = f"api/Departamentos/{idDepartamento}";
        response = requests.delete(f"{self.url}{endPoint}");
        return(response.status_code);        

    def modificarDepartamento(self, idDepartamento, nombre, localidad):
        endPoint = f"api/Departamentos";

        departamento = {
        "idDepartamento": idDepartamento,
        "nombre": nombre,
        "localidad": localidad
        }

        response = requests.put(f"{self.url}{endPoint}", json=departamento);
        return(response.status_code);        

    def insertarDepartamento(self, idDepartamento, nombre, localidad):
        endPoint = f"api/Departamentos";

        departamento = {
            "idDepartamento": idDepartamento,
            "nombre": nombre,
            "localidad": localidad
        }

        response = requests.post(f"{self.url}{endPoint}", json=departamento);
        return(response.status_code);        