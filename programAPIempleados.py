from services.serviceempleados import ServiceEmpleados
from models.empleado import Empleado

miServicioEmpleados = ServiceEmpleados()

respuestaToken = miServicioEmpleados.loginEmpleado(7698, "Negro");
print(f"Respuesta Token: {respuestaToken}");

print(f"\nPerfil");

datosPerfilJSON = miServicioEmpleados.devolverPerfilJSON(respuestaToken);
print(f"Datos del perfil JSON: {datosPerfilJSON}");

miEmpleado = Empleado();
miEmpleado = miServicioEmpleados.devolverPerfilMODELO(respuestaToken);
print(f"Datos del perfil MODELO: idEmpleado: {miEmpleado.idEmpleado} - {miEmpleado.apellido} - {miEmpleado.oficio} - {miEmpleado.idDepartamento}");

