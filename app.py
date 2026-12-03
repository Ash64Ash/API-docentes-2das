
from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///escuela.db"

db = SQLAlchemy(app)


class Docente(db.Model):
    numero = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    especialidad = db.Column(db.String(100), nullable=False)

    def datos(self):
        return {
            "numero": self.numero,
            "nombre": self.nombre,
            "especialidad": self.especialidad
        }


with app.app_context():
    db.create_all()


@app.route("/docentes", methods=["POST"])
def agregar():
    datos = request.get_json(silent=True)

    if not isinstance(datos, dict) or not all(
        c in datos for c in ["numero", "nombre", "especialidad"]
    ):
        return jsonify({"mensaje": "Datos incompletos"}), 400

    if type(datos["numero"]) is not int or datos["numero"] <= 0:
        return jsonify({"mensaje": "Numero de empleado invalido"}), 400

    if not all(
        isinstance(datos[c], str) and datos[c].strip()
        for c in ["nombre", "especialidad"]
    ):
        return jsonify({"mensaje": "Datos invalidos"}), 400

    if db.session.get(Docente, datos["numero"]):
        return jsonify({"mensaje": "El docente ya existe"}), 409

    docente = Docente(
        numero=datos["numero"],
        nombre=datos["nombre"],
        especialidad=datos["especialidad"]
    )

    db.session.add(docente)
    db.session.commit()

    return jsonify(docente.datos()), 201


@app.route("/docentes/<int:numero>", methods=["GET"])
def buscar(numero):
    docente = db.session.get(Docente, numero)

    if docente is None:
        return jsonify({"mensaje": "Docente no encontrado"}), 404

    return jsonify(docente.datos()), 200


@app.route("/docentes/<int:numero>", methods=["PUT"])
def actualizar(numero):
    docente = db.session.get(Docente, numero)

    if docente is None:
        return jsonify({"mensaje": "Docente no encontrado"}), 404

    datos = request.get_json(silent=True)

    if not isinstance(datos, dict) or not all(
        c in datos for c in ["nombre", "especialidad"]
    ):
        return jsonify({"mensaje": "Datos incompletos"}), 400

    if not all(
        isinstance(datos[c], str) and datos[c].strip()
        for c in ["nombre", "especialidad"]
    ):
        return jsonify({"mensaje": "Datos invalidos"}), 400

    docente.nombre = datos["nombre"]
    docente.especialidad = datos["especialidad"]

    db.session.commit()

    return jsonify(docente.datos()), 200


@app.route("/docentes/<int:numero>", methods=["DELETE"])
def eliminar(numero):
    docente = db.session.get(Docente, numero)

    if docente is None:
        return jsonify({"mensaje": "Docente no encontrado"}), 404

    db.session.delete(docente)
    db.session.commit()

    return jsonify({"mensaje": "Docente eliminado"}), 200


if __name__ == "__main__":
    app.run(port=5000)
