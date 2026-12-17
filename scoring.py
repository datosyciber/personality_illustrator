# Mapeo respuestas

paisaje = {
    "espacio": {"misterio": 3, "estructura": 2, "luminosidad": -1},
    "valle_primavera": {"misterio": -1, "estructura": -3, "luminosidad": 2},
    "desierto": {"misterio": -2, "estructura": 2, "luminosidad": 2},
    "playa": {"energía": 1, "estructura": -2, "luminosidad": 2},
}

dibujo = {
    "acuarelas_tinta_negra": {"estructura": -2, "misterio": 2, "energía": 1},
    "lápiz_sobre_fondo_blanco": {"estructura": 3, "misterio": -3, "luminosidad": 3},
    "carboncillo": {"estructura": 1, "misterio": 2, "luminosidad": -3},
    "mix": {"energía": 3, "misterio": 2, "estructura": -1},
}

color = {
    "negro": {"luminosidad": -3, "misterio": 2},
    "morado": {"misterio": 2, "luminosidad": -1},
    "rojo": {"energía": 3, "misterio": -1},
    "verde": {"estructura": -2, "energía": 1},
    "azul": {"estructura": 1, "energía": -1},
    "amarillo": {"luminosidad": 3, "energía": 2},
}

momento_dia = {
    "amanecer": {"luminosidad": 2, "energía": 1, "misterio": -1},
    "atardecer": {"energía": 1, "misterio": 2, "luminosidad": 1},
    "medianoche": {"luminosidad": -3, "misterio": 3, "energía": -1},
    "mediodía": {"luminosidad": 3, "misterio": -3, "energía": 1},
}

cumpleaños = {
    "gran_fiesta": {"energía": 3, "luminosidad": 2, "misterio": -2},
    "amigos_y_familia_cercanos": {"energía": -2, "luminosidad": 1, "misterio": -1},
    "algo_diferente_y_salir_de_la_zona_de_confort": {"energía": 2, "misterio": 3, "estructura": -1},
}

# Diccionario maestro

catalogo = {
    "paisaje": paisaje,
    "dibujo": dibujo,
    "color": color,
    "momento_dia": momento_dia,
    "cumpleaños": cumpleaños,
}


# Funciones

def normalizar_minmax(valor, minimo=-14, maximo=14):
    # Valor siempre dentro del rango [0.0, 1.0]
    escalado = (valor - minimo) / (maximo - minimo)
    return max(0.0, min(1.0, escalado))


def calcular_rasgos(answer):
    if set(answer.keys()) != set(catalogo.keys()):
        raise ValueError(f"Claves inválidas. Se esperaban: {list(catalogo.keys())}")

    vector = {"energía": 0, "misterio": 0, "estructura": 0, "luminosidad": 0}

    for categoria, opcion in answer.items():
        opciones_categoria = catalogo[categoria]

        if opcion not in opciones_categoria:
            raise ValueError(f"Opción '{opcion}' no válida para '{categoria}'")

        pesos_opcion = opciones_categoria[opcion]
        for rasgo, puntos in pesos_opcion.items():
            vector[rasgo] += puntos

    vector_normalizado = {
        rasgo: round(normalizar_minmax(puntuacion), 3)
        for rasgo, puntuacion in vector.items()
    }

    return vector_normalizado