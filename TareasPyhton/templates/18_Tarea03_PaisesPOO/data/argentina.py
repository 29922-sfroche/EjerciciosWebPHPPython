# Tarea03_PaisesPOO/data/argentina.py (ACTUALIZADO CON MÁS CIUDADES)

ARGENTINA_DATA = {
    'nombre': 'Argentina',
    'capital': 'Buenos Aires',
    'provincias': [
        {'nombre': 'Buenos Aires', 'ciudades': [
            'La Plata', 
            'Mar del Plata', 
            'Bahía Blanca', 
            'Tandil', 
            'Pilar', 
            'Quilmes', 
            'Lomas de Zamora' # 7 Ciudades
        ]},
        {'nombre': 'Córdoba', 'ciudades': [
            'Córdoba Capital', 
            'Río Cuarto', 
            'Villa Carlos Paz', 
            'San Francisco' # 4 Ciudades
        ]},
        {'nombre': 'Mendoza', 'ciudades': [
            'Mendoza Capital', 
            'San Rafael', 
            'Malargüe', 
            'San Martín', 
            'Godoy Cruz', 
            'Tunuyán' # 6 Ciudades
        ]},
        {'nombre': 'Santa Fe', 'ciudades': [
            'Rosario', 
            'Santa Fe Capital', 
            'Rafaela' # 3 Ciudades
        ]},
    ]
}

def get_data_argentina():
    return ARGENTINA_DATA