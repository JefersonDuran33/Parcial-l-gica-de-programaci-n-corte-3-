# ==========================================
# PROGRAMA: TABLA DE POSICIONES MUNDIAL
# ==========================================

# Lista de equipos
equipos = {}

# Cantidad de equipos
cantidad = int(input("¿Cuántos equipos tendrá el grupo?: "))

# Registrar equipos
for i in range(cantidad):
    nombre = input(f"Ingrese el nombre del equipo {i+1}: ")
    
    equipos[nombre] = {
        "puntos": 0,
        "gf": 0,   # goles a favor
        "gc": 0    # goles en contra
    }

# Cantidad de partidos
partidos = int(input("\n¿Cuántos partidos desea registrar?: "))

# Registrar partidos
for i in range(partidos):

    print(f"\nPARTIDO {i+1}")

    equipo1 = input("Equipo 1: ")
    goles1 = int(input(f"Goles de {equipo1}: "))

    equipo2 = input("Equipo 2: ")
    goles2 = int(input(f"Goles de {equipo2}: "))

    # Guardar goles
    equipos[equipo1]["gf"] += goles1
    equipos[equipo1]["gc"] += goles2

    equipos[equipo2]["gf"] += goles2
    equipos[equipo2]["gc"] += goles1

    # Calcular puntos
    if goles1 > goles2:
        equipos[equipo1]["puntos"] += 3
        print(f"{equipo1} gana y suma 3 puntos")

    elif goles2 > goles1:
        equipos[equipo2]["puntos"] += 3
        print(f"{equipo2} gana y suma 3 puntos")

    else:
        equipos[equipo1]["puntos"] += 1
        equipos[equipo2]["puntos"] += 1
        print("Empate, ambos suman 1 punto")

# Mostrar tabla
print("\n===================================")
print(" TABLA DE POSICIONES")
print("===================================")

# Ordenar por puntos
tabla = sorted(
    equipos.items(),
    key=lambda x: x[1]["puntos"],
    reverse=True
)

# Mostrar resultados
for posicion, (equipo, datos) in enumerate(tabla, start=1):

    print(f"""
{posicion}. {equipo}
Puntos: {datos['puntos']}
Goles a favor: {datos['gf']}
Goles en contra: {datos['gc']}
""")
