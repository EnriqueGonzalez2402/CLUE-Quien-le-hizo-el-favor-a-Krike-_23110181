import random
import unicodedata


# ==========================
# FUNCION PARA NORMALIZAR
# ==========================
def normalizar(texto):
    texto = texto.lower().strip()
    texto = ''.join(
        c for c in unicodedata.normalize('NFD', texto)
        if unicodedata.category(c) != 'Mn'
    )
    return texto


# ==========================
# DATOS DEL JUEGO
# ==========================
personajes = [
    "Gabriela",
    "César",
    "Mónica",
    "Jesús",
    "Noemí"
]

lugares = [
    "Laboratorio",
    "Oficina",
    "Casa",
    "Taller",
    "Universidad"
]

metodos = [
    "Sabotaje eléctrico",
    "Café adulterado",
    "Accidente programado",
    "Encierro intencional",
    "Caída provocada"
]


# ==========================
# PISTAS
# ==========================
pistas = {
    "Gabriela": "Se encontró un contrato roto cerca del cuerpo.",
    "César": "Había planos de una patente desaparecidos.",
    "Mónica": "Una grabadora estaba encendida en la escena.",
    "Jesús": "Se halló un chat extraño generado por IA.",
    "Noemí": "Documentos de inversión estaban sobre la mesa.",

    "Laboratorio": "Hay olor a cables quemados.",
    "Oficina": "Una taza de café quedó servida.",
    "Casa": "La puerta principal estaba abierta.",
    "Taller": "Herramientas tiradas por el suelo.",
    "Universidad": "Una cámara dejó de grabar.",

    "Sabotaje eléctrico": "El sistema eléctrico fue manipulado.",
    "Café adulterado": "Se detectó una sustancia en una bebida.",
    "Accidente programado": "Un robot ejecutó una orden anómala.",
    "Encierro intencional": "La cerradura fue bloqueada desde fuera.",
    "Caída provocada": "Hay marcas de forcejeo cerca de una escalera."
}


# ==========================
# HISTORIAS FINALES
# ==========================
historias = {
    "Gabriela":
        "Gabriela fue expulsada del proyecto por Krike. "
        "En venganza manipuló uno de sus prototipos y decidió hacerle el favor.",

    "César":
        "César quería robar la patente de Krike. "
        "Sabía que eliminándolo tendría el camino libre.",

    "Mónica":
        "Mónica descubrió un secreto que Krike escondía. "
        "Decidió silenciarlo para siempre.",

    "Jesús":
        "Jesús fue difamado por una IA y culpó a Krike. "
        "La ira lo llevó a cometer el crimen.",

    "Noemí":
        "Noemí perdería millones si Krike abandonaba el proyecto. "
        "Eliminarlo parecía la mejor inversión."
}


# ==========================
# BUCLE PRINCIPAL
# ==========================
while True:

    # random del caso
    culpable = random.choice(personajes)
    lugar = random.choice(lugares)
    metodo = random.choice(metodos)

    # inicio
    print("\n======================================")
    print(" CLUE: ¿Quién le hizo el favor a Krike?")
    print("======================================")

    print("""
Krike, un brillante ingeniero mecatrónico,
apareció misteriosamente "favorecido"
dentro de su laboratorio.

Cinco personas cercanas a él tenían motivos.

Tu misión:
descubrir quién le hizo el favor,
cómo lo hizo y dónde ocurrió.
""")

    # mostrar opciones
    print("SOSPECHOSOS:")
    for p in personajes:
        print("-", p)

    print("\nLUGARES:")
    for l in lugares:
        print("-", l)

    print("\nMÉTODOS:")
    for m in metodos:
        print("-", m)

    # mostrar pistas
    print("\nPISTAS ENCONTRADAS:")
    print("-", pistas[culpable])
    print("-", pistas[lugar])
    print("-", pistas[metodo])

    # entradas
    print("\nHaz tu acusación detective:\n")

    usuario_culpable = input("¿Quién fue?: ")
    usuario_lugar = input("¿Dónde ocurrió?: ")
    usuario_metodo = input("¿Cómo ocurrió?: ")

    # validar
    if (normalizar(usuario_culpable) == normalizar(culpable) and
        normalizar(usuario_lugar) == normalizar(lugar) and
        normalizar(usuario_metodo) == normalizar(metodo)):

        print("\n¡CASO RESUELTO!")
        print("Descubriste la verdad.\n")

        print("HISTORIA FINAL:")
        print(historias[culpable])

    else:
        print("\nFallaste detective...")
        print("La verdad era:")
        print("Culpable:", culpable)
        print("Lugar:", lugar)
        print("Método:", metodo)

    # volver a jugar
    repetir = input("\n¿Quieres jugar otra vez? (s/n): ")

    if normalizar(repetir) != "s":
        print("""
        ======================================
        Gracias por jugar CLUE:
        ¿Quién le hizo el favor a Krike?
        ======================================
        Krike puede descansar... quizá.
        """)
        break