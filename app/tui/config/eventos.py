from textual.widgets import Label

from config.buscador import buscar
from config.formateador import formateadorSong


# SE ACTUALIZA EN CONTAINER DE "SONGS" CADA QUE SE ESCRIBE ALGO EN "SEARCH"
def actualizarLista(ui, texto: str) -> list: 
    filtradas = buscar(texto)
    
    ui.musica.remove_children()

    if filtradas:

        for titulo, artista, duracion in filtradas:
            nombre_final = "  " + formateadorSong(titulo, duracion)
            ui.musica.mount(Label(nombre_final, classes = "txt"))

    else : 
        ui.musica.mount(Label("Sin resultados", classes = "txt"))
