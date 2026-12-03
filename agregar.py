import requests

datos = {
    "numero": int(input("Numero de empleado: ")),
    "nombre": input("Nombre: "),
    "especialidad": input("Especialidad: ")
}

respuesta = requests.post(
    "http://127.0.0.1:5000/docentes",
    json=datos,
    timeout=10
)

print("Codigo HTTP:", respuesta.status_code)
print(respuesta.json())