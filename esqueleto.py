import random

# personajes
personajes = [
    "Gabriela",
    "César",
    "Mónica",
    "Jesús",
    "Noemí"
]

# lugares
lugares = [
    "Laboratorio",
    "Oficina",
    "Casa",
    "Taller",
    "Universidad"
]

# métodos
metodos = [
    "Sabotaje eléctrico",
    "Café adulterado",
    "Accidente programado",
    "Encierro intencional",
    "Caída provocada"
]

# random del caso
culpable = random.choice(personajes)
lugar = random.choice(lugares)
metodo = random.choice(metodos)

print("CLUE: ¿Quién le hizo el favor a Krike?")
print("Caso generado...")

print("\nDebes descubrir:")

print("\nSOSPECHOSOS:")
for p in personajes:
    print("-", p)

print("\nLUGARES:")
for l in lugares:
    print("-", l)

print("\nMÉTODOS:")
for m in metodos:
    print("-", m)


# entrada del jugador
print("\nHaz tu acusación detective:\n")

usuario_culpable = input("¿Quién fue?: ")
usuario_lugar = input("¿Dónde ocurrió?: ")
usuario_metodo = input("¿Cómo ocurrió?: ")


# validar
if (usuario_culpable == culpable and
    usuario_lugar == lugar and
    usuario_metodo == metodo):

    print("\n¡CASO RESUELTO!")
    print("Descubriste la verdad.")

else:
    print("\nFallaste detective...")
    print("La verdad era:")
    print("Culpable:", culpable)
    print("Lugar:", lugar)
    print("Método:", metodo)