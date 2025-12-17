# Tarea03_PaisesPOO/data/colombia.py (ACTUALIZADO CON MÁS CIUDADES Y DEPARTAMENTOS)

COLOMBIA_DATA = {
    'nombre': 'Colombia',
    'capital': 'Bogotá',
    'provincias': [ 
        {'nombre': 'Cundinamarca', 'ciudades': [
            'Bogotá D.C.', 
            'Soacha', 
            'Facatativá',
            'Chía',
            'Zipaquirá',
            'Fusagasugá' # 6 Ciudades/Municipios
        ]},
        {'nombre': 'Antioquia', 'ciudades': [
            'Medellín', 
            'Envigado', 
            'Itagüí',
            'Bello',
            'Rionegro',
            'Sabaneta',
            'Caldas' # 7 Ciudades/Municipios
        ]},
        {'nombre': 'Valle del Cauca', 'ciudades': [
            'Cali', 
            'Buenaventura', 
            'Palmira',
            'Tuluá',
            'Buga' # 5 Ciudades/Municipios
        ]},
        # === Nuevos Departamentos Agregados ===
        {'nombre': 'Santander', 'ciudades': [
            'Bucaramanga',
            'Floridablanca',
            'Barrancabermeja',
            'Giron' # 4 Ciudades/Municipios
        ]},
    ]
}

def get_data_colombia():
    return COLOMBIA_DATA