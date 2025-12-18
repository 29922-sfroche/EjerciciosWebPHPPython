from flask import Flask, request
from abc import ABC, abstractmethod

app = Flask(__name__)

# ===============================
# INTERFAZ
# ===============================
class Parlanchin(ABC):
    @abstractmethod
    def hablar(self):
        pass


# ===============================
# CLASE ABSTRACTA
# ===============================
class Animal(Parlanchin, ABC):

    def __init__(self, tipo, estado):
        self.tipo = tipo
        self.estado = estado

    @abstractmethod
    def hablar(self):
        pass


# ===============================
# CLASES HIJAS
# ===============================
class Perro(Animal):
    def __init__(self, estado, raza):
        super().__init__("Perro", estado)
        self.raza = raza

    def hablar(self):
        return "Guau Guau"


class Gato(Animal):
    def __init__(self, estado, habitat):
        super().__init__("Gato", estado)
        self.habitat = habitat

    def hablar(self):
        return "Miau Miau"


class Vaca(Animal):
    def __init__(self, estado, color):
        super().__init__("Vaca", estado)
        self.color = color

    def hablar(self):
        return "Muuuu"


class Cucu(Animal):
    def __init__(self, estado, canto):
        super().__init__("Cucu", estado)
        self.canto = canto

    def hablar(self):
        return "Cucu Cucu"


class Dinosaurio(Animal):
    def __init__(self, estado, era):
        super().__init__("Dinosaurio", estado)
        self.era = era

    def hablar(self):
        return "Roarrr"


# ===============================
# RUTA PRINCIPAL
# ===============================
@app.route("/", methods=["GET", "POST"])
def index():

    animal = ""
    sonido = ""
    info = ""
    audio = ""
    estado = False

    if request.method == "POST":

        animal = request.form.get("animal")
        estado = True if request.form.get("estado") else False

        if animal == "Perro":
            raza = request.form.get("raza")
            obj = Perro(estado, raza)
            sonido = obj.hablar()
            info = f"Raza: {raza}"
            audio = "perro.mp3"

        elif animal == "Gato":
            habitat = request.form.get("habitat")
            obj = Gato(estado, habitat)
            sonido = obj.hablar()
            info = f"Hábitat: {habitat}"
            audio = "gato.mp3"

        elif animal == "Vaca":
            color = request.form.get("color")
            obj = Vaca(estado, color)
            sonido = obj.hablar()
            info = f"Color de pelaje: {color}"
            audio = "vaca.mp3"

        elif animal == "Cucu":
            canto = request.form.get("canto")
            obj = Cucu(estado, canto)
            sonido = obj.hablar()
            info = f"Tipo de canto: {canto}"
            audio = "cucu.mp3"

        elif animal == "Dinosaurio":
            era = request.form.get("era")
            obj = Dinosaurio(estado, era)
            sonido = obj.hablar()
            info = f"Era: {era}"
            audio = "dinosaurio.mp3"

    return f"""
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<title>Animales</title>

<style>
body {{
    font-family: Arial, sans-serif;
    background-color: #f5f5f5;
    padding: 30px;
}}

h2 {{
    text-align: center;
}}

form {{
    max-width: 500px;
    margin: auto;
    background: #ffffff;
    padding: 25px 30px;
    border-radius: 8px;
    border: 1px solid #ddd;
}}

label {{
    display: block;
    margin-bottom: 12px;
    font-size: 15px;
}}

.campo {{
    display: none;
    margin: 15px 0;
}}

.estado {{
    margin: 15px 0;
}}

button {{
    width: 100%;
    padding: 12px;
    background-color: #2f49c6;
    color: white;
    border: none;
    border-radius: 6px;
}}

.resultado {{
    max-width: 500px;
    margin: 25px auto;
    background: #ffffff;
    padding: 20px;
    border-radius: 8px;
    border: 1px solid #ddd;
}}

audio {{
    width: 100%;
    margin-top: 10px;
}}
</style>

<script>
function mostrarCampos() {{
    document.querySelectorAll(".campo").forEach(c => c.style.display = "none");
    const animal = document.querySelector('input[name="animal"]:checked');
    if (animal) {{
        document.getElementById(animal.value).style.display = "block";
    }}
}}
</script>

</head>
<body>

<h2>Seleccione un animal</h2>

<form method="post">
<label><input type="radio" name="animal" value="Perro" onclick="mostrarCampos()"> Perro</label>
<label><input type="radio" name="animal" value="Gato" onclick="mostrarCampos()"> Gato</label>
<label><input type="radio" name="animal" value="Vaca" onclick="mostrarCampos()"> Vaca</label>
<label><input type="radio" name="animal" value="Cucu" onclick="mostrarCampos()"> Cucu</label>
<label><input type="radio" name="animal" value="Dinosaurio" onclick="mostrarCampos()"> Dinosaurio</label>

<div id="Perro" class="campo">
<select name="raza">
<option>Labrador</option><option>Golden</option><option>Husky</option><option>Cocker</option>
</select>
</div>

<div id="Gato" class="campo">
<select name="habitat">
<option>Interior</option><option>Callejero</option><option>Granja</option>
</select>
</div>

<div id="Vaca" class="campo">
<select name="color">
<option>Blanco</option><option>Negro</option><option>Bayo</option>
</select>
</div>

<div id="Cucu" class="campo">
<select name="canto">
<option>Territorial</option><option>Melódico</option><option>Alarma</option>
</select>
</div>

<div id="Dinosaurio" class="campo">
<select name="era">
<option>Triásico</option><option>Jurásico</option><option>Cretácico</option>
</select>
</div>

<div class="estado">
<label><input type="checkbox" name="estado"> Vivo</label>
</div>

<button type="submit">Hablar</button>
</form>

{"" +
("<div class='resultado'>"
 f"<p><b>Animal:</b> {animal}</p>"
 f"<p>{info}</p>"
 f"<p><b>Estado:</b> {'VIVO' if estado else 'MUERTO'}</p>"
 +
 (f"<p><b>Sonido:</b> {sonido}</p><audio controls autoplay src='/sounds/{audio}'></audio>"
  if estado else "<p>El animal está muerto, no emite sonido.</p>")
 +
 "<form method='get'><button type='submit'>Intentar otra vez</button></form>"
 "</div>") if animal else ""
}

</body>
</html>
"""


if __name__ == "__main__":
    app.run(debug=True)
