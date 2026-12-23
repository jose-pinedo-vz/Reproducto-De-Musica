from textual.widgets import Label

from config.buscador import buscar
from config.formateador import formateadorSong


# SE ACTUALIZA EN CONTAINER DE "SONGS" CADA QUE SE ESCRIBE ALGO EN "SEARCH"
def actualizarLista(ui, texto: str) -> None: 
    filtradas = buscar(texto)
    
    ui.musica.remove_children()

    if filtradas:

        for titulo, artista, duracion in filtradas:
            nombreFinal = "  " + formateadorSong(titulo, duracion)
            ui.musica.mount(Label(nombreFinal, classes = "txt"))

    else : 
        ui.musica.mount(Label("Sin resultados", classes = "txt"))

# SE ACTUALIZA EL PORCENTAJE DE LA BARRA
def actualizarPorcentajeBarra(ancho: int, x: int) -> int:
    if ancho <= 0: 
        return 0

    anchoFinal = ancho - 1

    posicion = x
    if posicion >= ancho:
        posicion = anchoFinal
    if posicion < 0: 
        posicion = 0

    if ancho == 1:
        porcentaje = 100
    else: 
        porcentaje = round((posicion / anchoFinal) * 100)

    return porcentaje

# SE ACTUALIZA LOS SEGUNDOS DE LA BARRA DE PROGRESO
def actualizarSegundosBarraProgreso(actual: int, total: int) -> int:
    if total > 0: 
        avance = round(actual / total * 100)
        return avance
    else: 
        return 0
