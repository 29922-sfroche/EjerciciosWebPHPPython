#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Formulario de Vehículos - VERSIÓN SIMPLE
"""

from flask import Flask, request
import base64

app = Flask(__name__)

print("="*60)
print("FORMULARIO DE VEHÍCULOS - INICIADO")
print("="*60)

@app.route('/', methods=['GET', 'POST'])
def formulario_vehiculo():

    if request.method == 'GET':
        # FORMULARIO (MISMA LÓGICA, SOLO DISEÑO NUEVO)
        return '''
        <!DOCTYPE html>
        <html lang="es">
        <head>
            <meta charset="UTF-8">
            <title>Formulario Vehículo</title>
            <meta name="viewport" content="width=device-width, initial-scale=1">

            <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css" rel="stylesheet">
        </head>

        <body class="bg-light">

        <div class="container mt-4">

            <div class="text-center mb-4">
                <h4 class="mb-1">DEPARTAMENTO DE CIENCIAS DE LA COMPUTACIÓN</h4>
                <h5 class="mb-1">INGENIERÍA EN TECNOLOGÍAS</h5>
                <h6 class="text-muted">APLICACIONES DE TECNOLOGÍAS WEB – PHP BÁSICO</h6>
            </div>

            <!-- FORMULARIO -->
            <div class="card shadow-sm">
                <div class="card-header text-center fw-bold">
                    INGRESO DE DATOS
                </div>

                <div class="card-body">
                    <form method="POST" enctype="multipart/form-data">

                        <div class="mb-3">
                            <label class="form-label fw-semibold">Placa</label>
                            <input type="text" name="placa" class="form-control" required>
                        </div>

                        <div class="mb-3">
                            <label class="form-label fw-semibold">Marca</label>
                            <select name="marca" class="form-select" required>
                                <option value="1">Chévrolet</option>
                                <option value="2">Ford</option>
                                <option value="3">Fiat</option>
                                <option value="4">Audi</option>
                                <option value="5">Toyota</option>
                            </select>
                        </div>

                        <div class="mb-3">
                            <label class="form-label fw-semibold d-block">Combustible</label>

                            <div class="form-check form-check-inline">
                                <input class="form-check-input" type="radio" name="combustible" value="Gasolina" checked>
                                <label class="form-check-label">Gasolina</label>
                            </div>

                            <div class="form-check form-check-inline">
                                <input class="form-check-input" type="radio" name="combustible" value="Diesel">
                                <label class="form-check-label">Diesel</label>
                            </div>
                        </div>

                        <div class="mb-3">
                            <label class="form-label fw-semibold d-block">Accesorios</label>

                            <div class="form-check form-check-inline">
                                <input class="form-check-input" type="checkbox" name="radio">
                                <label class="form-check-label">Radio</label>
                            </div>

                            <div class="form-check form-check-inline">
                                <input class="form-check-input" type="checkbox" name="aros">
                                <label class="form-check-label">Aros</label>
                            </div>
                        </div>

                        <div class="mb-3">
                            <label class="form-label fw-semibold">Foto</label>
                            <input type="file" name="foto" class="form-control" accept="image/*">
                            <div class="form-text">Opcional. Formatos comunes: JPG, PNG, GIF.</div>
                        </div>

                        <div class="mb-3">
                            <label class="form-label fw-semibold">Comentarios</label>
                            <textarea name="comentarios" rows="3" class="form-control"></textarea>
                        </div>

                        <div class="text-center">
                            <button class="btn btn-primary px-4">ENVIAR</button>
                        </div>

                    </form>
                </div>
            </div>

            <div class="text-center mt-3">
                <a href="/" class="btn btn-secondary btn-sm">Volver al Menú</a>
            </div>

        </div>

        </body>
        </html>
        '''

    # PROCESAR DATOS 
    print("\n PROCESANDO FORMULARIO...")

    # Obtener datos
    placa = request.form.get('placa', '').strip()
    marca_valor = request.form.get('marca', '1')
    combustible = request.form.get('combustible', 'Gasolina')
    comentarios = request.form.get('comentarios', '').strip()

    # Debug
    print(f"Placa: {placa}")
    print(f"Marca: {marca_valor}")
    print(f"Combustible: {combustible}")
    print(f"Radio: {'Sí' if 'radio' in request.form else 'No'}")
    print(f"Aros: {'Sí' if 'aros' in request.form else 'No'}")

    # Procesar accesorios
    accesorios = []
    if 'radio' in request.form:
        accesorios.append("Radio")
    if 'aros' in request.form:
        accesorios.append("Aros")

    accesorios_html = "<br>".join(accesorios) if accesorios else "Ninguno"

    # Procesar marca
    marcas = {
        '1': 'Chévrolet',
        '2': 'Ford',
        '3': 'Fiat',
        '4': 'Audi',
        '5': 'Toyota'
    }
    marca_nombre = marcas.get(marca_valor, 'Desconocida')

    # Procesar imagen
    imagen_base64 = None
    if 'foto' in request.files:
        archivo = request.files['foto']
        if archivo and archivo.filename:
            print(f"📸 Procesando imagen: {archivo.filename}")
            try:
                # Convertir a base64
                contenido = archivo.read()
                img_base64 = base64.b64encode(contenido).decode('utf-8')

                # Determinar tipo
                filename = archivo.filename.lower()
                mime_type = 'image/jpeg'
                if filename.endswith('.png'):
                    mime_type = 'image/png'
                elif filename.endswith('.gif'):
                    mime_type = 'image/gif'

                imagen_base64 = f"data:{mime_type};base64,{img_base64}"
                print("Imagen procesada")
            except:
                print("Error procesando imagen")

    print("Procesamiento completado")

    # RESULTADOS
    html = f'''
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <title>Resultados</title>
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css" rel="stylesheet">
    </head>

    <body class="bg-light">
        <div class="container mt-4">

            <div class="text-center mb-4">
                <h4 class="mb-1">DEPARTAMENTO DE CIENCIAS DE LA COMPUTACIÓN</h4>
                <h5 class="mb-1">INGENIERÍA EN TECNOLOGÍAS</h5>
                <h6 class="text-muted">APLICACIONES DE TECNOLOGÍAS WEB – PHP BÁSICO</h6>
            </div>

            <div class="row justify-content-center">
                <div class="col-md-8 col-lg-7">
                    <div class="card shadow-sm">
                        <div class="card-header text-center fw-bold">
                            DATOS DEL VEHÍCULO
                        </div>
                        <div class="card-body p-3">
                            <table class="table table-sm table-bordered mb-0">
                                <tr><th style="width:35%">Placa</th><td>{placa}</td></tr>
                                <tr><th>Marca</th><td>{marca_nombre}</td></tr>
                                <tr><th>Combustible</th><td>{combustible}</td></tr>
                                <tr><th>Accesorios</th><td>{accesorios_html}</td></tr>
                                <tr><th>Comentarios</th><td>{comentarios or "Sin comentarios"}</td></tr>
                            </table>

                            <div class="text-center mt-3">
                                <div class="fw-semibold mb-2">Foto del Vehículo</div>
    '''

    if imagen_base64:
        html += f'''
                                <img src="{imagen_base64}" alt="Foto" class="img-fluid rounded" style="max-width:400px;">
        '''
    else:
        html += '''
                                <p class="text-muted mb-0">No se subió ninguna foto</p>
        '''

    html += '''
                            </div>
                        </div>
                    </div>

                    <div class="text-center mt-3">
                        <a href="vehiculo.py" class="btn btn-primary me-2">Regresar</a>
                    </div>

                </div>
            </div>

        </div>
    </body>
    </html>
    '''

    return html

if __name__ == '__main__':
    print("\n Ejecuta desde el menú principal")
    print("   Accede desde: http://localhost:5000")
    print("="*60)
