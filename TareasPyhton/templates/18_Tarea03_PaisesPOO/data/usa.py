# Tarea03_PaisesPOO/data/usa.py

USA_DATA = {
    'nombre': 'Estados Unidos (USA)',
    'capital': 'Washington D.C.',
    'provincias': [ # Usamos 'States'
        {'nombre': 'California', 'ciudades': ['Los Ángeles', 'San Francisco', 'San Diego']},
        {'nombre': 'Nueva York', 'ciudades': ['Nueva York', 'Búfalo', 'Rochester']},
        {'nombre': 'Texas', 'ciudades': ['Houston', 'Dallas', 'San Antonio']},
    ]
}

def get_data_usa():
    return USA_DATA