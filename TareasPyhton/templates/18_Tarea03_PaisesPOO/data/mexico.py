# Tarea03_PaisesPOO/data/mexico.py (ACTUALIZADO CON DURANGO Y VERACRUZ)

MEXICO_DATA = {
    'nombre': 'México',
    'capital': 'Ciudad de México',
    'provincias': [ 
        {'nombre': 'Jalisco', 'ciudades': ['Arandas', 'Puerto Vallarta', 'Chapala']},
        {'nombre': 'Chiapas', 'ciudades': ['Tuxtla Gutiérrez', 'San Cristóbal', 'Comitán', 'Palenque']},
        {'nombre': 'Michoacán', 'ciudades': ['Morelia', 'Uruapan']},
        {'nombre': 'Puebla', 'ciudades': ['Puebla', 'Tehuacán', 'Atlixco', 'Cholula']},
        # === Estados Agregados ===
        {'nombre': 'Durango', 'ciudades': ['Canelas', 'Cuencamé', 'Canatlán']},
        {'nombre': 'Veracruz', 'ciudades': ['Poza Rica', 'Córdoba', 'San Juan']},
    ]
}

def get_data_mexico():
    return MEXICO_DATA