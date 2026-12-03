import requests

numero = input("Numero de empleado: ")

respuesta = requests.delete(
    f"http://127.0.0.1:5000/docentes/{numero}",
    timeout=10
)

print("Codigo HTTP:", respuesta.status_code)
print(respuesta.json())