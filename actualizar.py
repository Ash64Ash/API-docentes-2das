import requests

numero = input("Numero de empleado: ")

datos = {
    "nombre": input("Nuevo nombre: "),
    "especialidad": input("Nueva especialidad: ")
}

respuesta = requests.put(
    f"http://127.0.0.1:5000/docentes/{numero}",
    json=datos,
    timeout=10
)

print("Codigo HTTP:", respuesta.status_code)
print(respuesta.json())