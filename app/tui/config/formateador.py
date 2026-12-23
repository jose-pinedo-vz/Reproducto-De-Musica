
def formateadorSong(nombre: str, duracion: str) -> str:
    puntosMaximos = 118

    ocupado = len(nombre) + len(duracion) + 2
    puntosNecesarios = puntosMaximos - ocupado

    if puntosNecesarios < 1:
        puntosNecesarios = 1

    puntos = ""
    for _ in range(puntosNecesarios):
        puntos += "."

    txtFormateado = nombre + " " + puntos + " " + duracion

    return txtFormateado

def formateadorDuracion(duracion: str) -> int: 
    min, seg = duracion.split(":")
    duracionFormateada = int(min) * 60 + int(seg)
    return duracionFormateada
