from flask import Flask, render_template_string, request

app = Flask(__name__, static_folder="sounds", static_url_path="/sounds")

ANIMALS = {
    "perro": {
        "clase": "Mamífero",
        "label": "Tipo de raza",
        "sound": "/sounds/perro.mp3",
        "opciones": ["Pastor Alemán", "Bulldog", "Labrador"],
        "mensaje": "El perro dice: Guau!",
    },
    "gato": {
        "clase": "Mamífero",
        "label": "Tipo de hábitat",
        "sound": "/sounds/gato.mp3",
        "opciones": ["Casa", "Campo", "Tejado"],
        "mensaje": "El gato dice: Miau!",
    },
    "vaca": {
        "clase": "Mamífero",
        "label": "Tipo de entorno",
        "sound": "/sounds/vaca.mp3",
        "opciones": ["Granja", "Campo", "Establo"],
        "mensaje": "La vaca dice: Muuu!",
    },
    "dinosaurio": {
        "clase": "Reptil",
        "label": "Era",
        "sound": "/sounds/dinosaurio.mp3",
        "opciones": ["Jurásico", "Cretácico", "Triásico"],
        "mensaje": "El dinosaurio ruge!",
    },
    "cucu": {
        "clase": "Ave",
        "label": "Tipo de vuelo",
        "sound": "/sounds/cucu.mp3",
        "opciones": ["Planeado", "Corto", "Alto"],
        "mensaje": "El cucú canta: cucú!",
    },
}

TEMPLATE = r"""<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>Polimorfismo con Sonido</title>

    <style>
        body {
            font-family: Arial;
            background: #f4f4f4;
        }

        .box {
            width: 520px;
            background: #fff;
            padding: 20px;
            margin: 40px auto;
            border-radius: 8px;
        }

        select,
        button {
            width: 100%;
            padding: 8px;
            margin-top: 10px;
        }

        .grupo {
            margin-bottom: 14px;
        }

        .resultado {
            margin-top: 20px;
            font-weight: bold;
            color: green;
        }

        audio {
            margin-top: 10px;
            width: 100%;
        }
    </style>

    <script>
        const opciones = {{ opciones | tojson }};

        function actualizarOpciones() {
            const radios = document.getElementsByName("animal");
            let animal = null;

            for (let r of radios) {
                if (r.checked) {
                    animal = r.value;
                    break;
                }
            }

            if (!animal) return;

            const tipo = document.getElementById("tipo");
            tipo.innerHTML = "";

            opciones[animal].forEach(op => {
                const option = document.createElement("option");
                option.value = op;
                option.text = op;
                tipo.add(option);
            });
        }

        // Al cargar, si venimos de POST, re-selecciona animal y tipo
        document.addEventListener("DOMContentLoaded", () => {
            const selectedAnimal = "{{ animal_seleccionado }}";
            const selectedTipo = "{{ tipo_seleccionado }}";

            if (selectedAnimal) {
                const radio = document.querySelector('input[name="animal"][value="' + selectedAnimal + '"]');
                if (radio) radio.checked = true;
                actualizarOpciones();
                if (selectedTipo) {
                    const sel = document.getElementById("tipo");
                    for (const opt of sel.options) {
                        if (opt.value === selectedTipo) {
                            opt.selected = true;
                            break;
                        }
                    }
                }
            }
        });
    </script>
</head>

<body>
    <div class="box">
        <h2>Seleccione un animal</h2>

        <form method="post">
            <div class="grupo">
                <strong>Animal:</strong><br>
                <label><input type="radio" name="animal" value="perro" onclick="actualizarOpciones()" required> Perro</label><br>
                <label><input type="radio" name="animal" value="gato" onclick="actualizarOpciones()"> Gato</label><br>
                <label><input type="radio" name="animal" value="vaca" onclick="actualizarOpciones()"> Vaca</label><br>
                <label><input type="radio" name="animal" value="dinosaurio" onclick="actualizarOpciones()"> Dinosaurio</label><br>
                <label><input type="radio" name="animal" value="cucu" onclick="actualizarOpciones()"> Cucu (Ave)</label>
            </div>

            <div class="grupo">
                <label>Tipo:</label>
                <select name="tipo" id="tipo" required></select>
            </div>

            <div class="grupo">
                <strong>Estado:</strong><br>
                <label><input type="checkbox" name="estado" {% if estado %}checked{% endif %}> Vivo</label>
            </div>

            <button type="submit">Hablar</button>
        </form>

        {% if resultado %}
            <div class="resultado">
                {{ resultado }}<br>
                {{ label_tipo }}: {{ tipo_seleccionado }}<br>
                Estado: {{ estado_texto }}<br><br>

                {% if estado %}
                    <audio id="sonidoAnimal" controls>
                        <source src="{{ sonido }}" type="audio/mpeg">
                    </audio>

                    <script>
                        window.addEventListener("load", function() {
                            const audio = document.getElementById("sonidoAnimal");
                            if (audio) {
                                audio.play(); // se reproduce UNA sola vez
                            }
                        });
                    </script>
                {% else %}
                    <em>El animal está muerto, no puede hablar.</em>
                {% endif %}
            </div>
        {% endif %}
    </div>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def index():
    resultado = ""
    estado_texto = ""
    tipo_seleccionado = ""
    label_tipo = ""
    sonido = ""
    estado = False
    animal_seleccionado = ""

    if request.method == "POST":
        animal_seleccionado = request.form.get("animal", "")
        tipo_seleccionado = request.form.get("tipo", "")
        estado = "estado" in request.form
        estado_texto = "VIVO" if estado else "MUERTO"

        if animal_seleccionado in ANIMALS:
            info = ANIMALS[animal_seleccionado]
            label_tipo = info["label"]
            sonido = info["sound"]

            # ✅ VALIDACIÓN: SOLO HABLA SI ESTÁ VIVO
            if estado:
                resultado = info["mensaje"]
            else:
                resultado = f"El {animal_seleccionado} está muerto, no puede hablar.<br>"
                sonido = ""  # por seguridad (aunque el template no mostrará audio si estado=False)

    return render_template_string(
        TEMPLATE,
        opciones={k: v["opciones"] for k, v in ANIMALS.items()},
        resultado=resultado,
        estado_texto=estado_texto,
        tipo_seleccionado=tipo_seleccionado,
        label_tipo=label_tipo,
        sonido=sonido,
        estado=estado,
        animal_seleccionado=animal_seleccionado,
    )

if __name__ == "__main__":
    app.run(debug=True)
