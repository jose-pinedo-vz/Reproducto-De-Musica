from textual.app import App, ComposeResult
from textual.containers import Container, Vertical, Horizontal
from textual.widgets import Label, Input
from textual_image.widget import Image

from config.formateador import formateadorSong
from widgets.widgets import Widgets
from canciones import Canciones
from config.buscador import buscar
from config.eventos import actualizarLista


class Intefaz(App):
    
    CSS_PATH = "tcss/style.tcss"

    def compose(self) -> ComposeResult:

        self.ui = Widgets()
        self.can = Canciones()
        self.actual = 0

        #ACOMODO

        with Vertical(id = "pantallaPrincipal"):
            with self.ui.buscar:
                yield Input(placeholder = "/ Buscar por nombre", id = "buscadorInteligente")

            with Horizontal(id = "contenedorTodo"):

                with Vertical(id = "columnaIzquierda"): 
                    with Horizontal(id = "exploradorPlay-Song"):
                        with self.ui.playlist:
                            yield Label("  Music", classes = "txt")
                            yield Label("  Music 1", classes = "txt")
                            yield Label("  Music 2", classes = "txt")
                            yield Label("  Music 3", classes = "txt")

                        with self.ui.musica:
                            if self.can.canciones:
                                for titulo, artista, duracion in self.can.canciones:
                                    nombre_final = "  " + formateadorSong(titulo, duracion)
                                    yield Label(nombre_final, classes = "txt")

                            else : 
                                yield Label("  Unknown .......................................................................................................... 00:00", classes = "txt")

                    with self.ui.progreso:
                        yield Label("00:00  |  00:00", classes = "txt")

                    with Horizontal(id = "botones"):
                        yield self.ui.atras
                        yield self.ui.play
                        yield self.ui.siguiente
                        yield self.ui.repetir


                with Vertical(id = "columnaDerecha"):
                    with self.ui.playing:
                        if self.can.canciones:
                            titulo, artista, duracion = self.can.canciones[self.actual]
                            yield Label(f"Name: {titulo}", classes = "txt")
                            yield Label(f"Artist: {artista}", classes = "txt")
                            yield Label(f"Duration: {duracion}", classes = "txt")
                            yield Label("Image: ", classes = "txt")
                            yield Image(self.ui.rutaImagen, classes = "imagen")

                        else: 
                            yield Label("Name: Unknown", classes = "txt")
                            yield Label("Artist: Unknown", classes = "txt")
                            yield Label("Duration: Unknown", classes = "txt")
                            yield Label("Image: ", classes = "txt")
                            yield Image(self.ui.rutaImagen, classes = "imagen")

                    with self.ui.volumen:
                        yield Label("50%", classes = "txt")

                    yield self.ui.barrs


    # EVENTOS

    # para ver que se escribe en el imput
    def on_input_changed(self, event: Input.Changed) -> None: 
        if event.input.id == "buscadorInteligente":
            actualizarLista(self.ui, event.value)

if __name__ == "__main__":
    app = Intefaz()
    app.run()
