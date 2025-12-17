# Tarea03_PaisesPOO/data/ecuador.py (ACTUALIZADO CON MÁS CIUDADES Y PROVINCIAS)

ECUADOR_DATA = {
    'nombre': 'Ecuador',
    'capital': 'Quito',
    'provincias': [
        {'nombre': 'Pichincha', 'ciudades': [
            'Quito', 
            'Rumiñahui (Sangolquí)', 
            'Mejía (Machachi)',
            'Pedro Moncayo (Tabacundo)',
            'Cayambe' # 5 Ciudades/Cantones
        ]},
        {'nombre': 'Guayas', 'ciudades': [
            'Guayaquil', 
            'Daule', 
            'Durán',
            'Samborondón',
            'Milagro',
            'Yaguachi' # 6 Ciudades/Cantones
        ]},
        {'nombre': 'Azuay', 'ciudades': [
            'Cuenca', 
            'Girón', 
            'Paute',
            'Gualaceo',
            'Sigsig' # 5 Ciudades/Cantones
        ]},
        {'nombre': 'Manabí', 'ciudades': [
            'Portoviejo', 
            'Manta', 
            'Chone',
            'Jipijapa' # 4 Ciudades/Cantones
        ]},
        # === Nuevas Provincias Agregadas ===
        {'nombre': 'Imbabura', 'ciudades': [
            'Ibarra',
            'Otavalo',
            'Cotacachi' # 3 Ciudades/Cantones
        ]},
    ]
}

def get_data_ecuador():
    return ECUADOR_DATA