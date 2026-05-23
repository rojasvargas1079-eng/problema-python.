
sesiones = [
    [1, 200, 10],
    [2, 50, 2],
    [3, 120, 5],
    [4, 300, 12],
    [5, 80, 1]
]

def clasificar_compromiso(duracion, clics):
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"

for sesion in sesiones:
    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]

    resultado = clasificar_compromiso(duracion, clics)

    print("Cliente", id_cliente, "→", resultado)
