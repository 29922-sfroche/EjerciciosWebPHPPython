import os
import importlib.util
import sys
from flask import Flask, render_template, send_from_directory, Response, request

directorio_base = os.path.dirname(os.path.abspath(__file__))
ruta_templates = os.path.join(directorio_base, 'templates')

app = Flask(__name__, template_folder=ruta_templates)

def ejecutar_flask_hijo(ruta_archivo, metodo='GET', datos=None):
    try:

        nombre_modulo = os.path.basename(ruta_archivo).replace('.py', '')
        spec = importlib.util.spec_from_file_location(nombre_modulo, ruta_archivo)
        modulo = importlib.util.module_from_spec(spec)
        
        sys.path.append(os.path.dirname(ruta_archivo))
        

        spec.loader.exec_module(modulo)
        if hasattr(modulo, 'app'):
            app_hija = modulo.app
            
            with app_hija.test_client() as cliente:
                if metodo == 'POST':
                    # reenviar datos de formulario o raw al endpoint '/'
                    respuesta = cliente.post('/', data=datos or {})
                else:
                    respuesta = cliente.get('/')
                return respuesta.data, respuesta.status_code
        else:
            return "<h1>Error</h1><p>El archivo .py no tiene una variable 'app = Flask(__name__)'</p>", 500
            
    except Exception as e:
        return f"<h1>Error al ejecutar el script</h1><p>{str(e)}</p>", 500
    finally:

        if os.path.dirname(ruta_archivo) in sys.path:
            sys.path.remove(os.path.dirname(ruta_archivo))

@app.route('/')
def menu_principal():
    estructura_proyectos = {}
    
 
    if os.path.exists(ruta_templates):

        for nombre in os.listdir(ruta_templates):
            ruta_completa = os.path.join(ruta_templates, nombre)
            if os.path.isdir(ruta_completa):
                archivos = [a for a in os.listdir(ruta_completa) if a.lower().endswith(('.html', '.py'))]
                if archivos:
                    estructura_proyectos[nombre] = archivos


        sueltos = [a for a in os.listdir(ruta_templates) 
                   if os.path.isfile(os.path.join(ruta_templates, a)) 
                   and a.lower().endswith(('.html', '.py')) and a != 'menu.html']
        
        if sueltos:
            estructura_proyectos['General (Sin Carpeta)'] = sueltos

    return render_template('menu.html', proyectos=estructura_proyectos)

@app.route('/<carpeta>/<archivo>', methods=['GET', 'POST'])
def servir_proyecto(carpeta, archivo):

    if carpeta == 'General (Sin Carpeta)':
        path_destino = ruta_templates
    else:
        path_destino = os.path.join(ruta_templates, carpeta)
    
    ruta_archivo_real = os.path.join(path_destino, archivo)

    try:

        # si es .py, ejecutar como app hija (soporta GET y POST)
        if archivo.lower().endswith('.py'):
            metodo = request.method
            datos = None
            if metodo == 'POST':
                datos = request.form if request.form else request.get_data()
            return ejecutar_flask_hijo(ruta_archivo_real, metodo=metodo, datos=datos)
        

        elif archivo.lower().endswith('.html'):
            if carpeta == 'General (Sin Carpeta)':
                return render_template(archivo)
            return render_template(f'{carpeta}/{archivo}')

        else:
            return send_from_directory(path_destino, archivo)

    except Exception as e:
        return f"Error: {e}", 404

if __name__ == '__main__':
    app.run(debug=True)