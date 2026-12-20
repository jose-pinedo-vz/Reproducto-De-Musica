from textual.widgets import Label

from config.buscador import buscar
from config.formateador import formateadorSong


# SE ACTUALIZA EN CONTAINER DE "SONGS" CADA QUE SE ESCRIBE ALGO EN "SEARCH"
def actualizarLista(ui, texto: str) -> None: 
    filtradas = buscar(texto)
    
    ui.musica.remove_children()

    if filtradas:

        for titulo, artista, duracion in filtradas:
            nombre_final = "  " + formateadorSong(titulo, duracion)
            ui.musica.mount(Label(nombre_final, classes = "txt"))

    else : 
        ui.musica.mount(Label("Sin resultados", classes = "txt"))

# se actualiza la barra del volumen 
def actualizarPorcentajeBarraVolumen(ancho: int, x: int) -> int:
    if ancho <= 0: 
        return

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
