# ESTE ARCHIVO ES PARA LOS ATAJOS DE TECLADO SOLAMENTE

from textual.binding import Binding

BINDINGS = [

    #Movimiento 
    Binding("j,down", "mover(1)", "Abajo"), # movimiento hacia abajo
    Binding("k,up", "mover(-1)", "Arriba"),  # movimiento hacia arriba
    Binding("G", "ir('final')", "Final"),  # ir hasta el final

    #Reproduccion
    Binding("enter", "reproducir", "Reproducion"),  # reproducir cancion
    Binding("space", "pausa", "Play/Pause"),  # reproducir - pausar
    Binding("h", "anterior", "Atras"),  # cancion anterior
    Binding("l", "siguiente", "Siguiente"),  # cancion siguiente

    #Acciones con carpetas o canciones
    Binding("x", "cortar", "Cortar"),  # cortar cancion
    Binding("p", "pegar", "Pegar"),  # pegar cancion
    Binding("r", "renombrar", "Renombrar"),  # renombrar cancion o carpeta
    Binding("V", "seleccionar_linea", "Linea"),  # seleccionar toda la linea

    #Buscar o salir
    Binding("slash", "buscar", "Buscar"),  # buscar solo canciones
    Binding("escape", "salir_buscar", "Salir"),  # salir de buscar

    #Pestañas
    Binding("tab", "pestaña(1)", "Siguiente pestaña", priority = True),  # cambiar de panel (de Izquierda a Derecha)
    Binding("shift+tab", "pestaña(-1)", "Anterior pestaña", priority = True),  #  cambiar de panel (de Derecha a Izquierda)

    #Ventanas
    Binding("ctrl+h", "panel('playlist')", "Izquierda"),  # cambiar de panel (playlist)
    Binding("ctrl+l", "panel('musica')", "Derecha"),  # cambiar de panel (musica)
    Binding("ctrl+k", "buscar", "Arriba"),  # cambiar de panel (buscar)
    Binding("ctrl+j", "panel('musica')", "Abajo"),  # cambiar de panel (musica)
]

SEQUENCES = {
    "gg" : "ir('inicio)'", # ir hasta el inicio
    "dd" : "eliminar", # eliminar una cancion
    "yy" : "copiar", # copiar una cancion
    "a" : "crear_carpeta", # crear una playlist
    ":q" : "quit" # salir de la app
}
