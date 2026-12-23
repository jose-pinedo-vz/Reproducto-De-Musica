from textual.app import App, ComposeResult
from textual.containers import Container, Vertical, Horizontal
from textual.widgets import Label, Input
from textual_image.widget import Image

from config.formateador import formateadorSong
from config.formateador import formateadorDuracion
from widgets.widgets import Widgets
from examples.canciones import Canciones
from examples.playlist import Playlist
from config.buscador import buscar
from config.eventos import actualizarLista


class Intefaz(App):
    
    CSS_PATH = "tcss/style.tcss"

    def compose(self) -> ComposeResult:

        self.ui = Widgets()
        self.can = Canciones()
        self.playlst = Playlist()
        self.actual = 0

        #ACOMODO

        with Vertical(id = "pantallaPrincipal"):
            with self.ui.buscar:
                yield Input(placeholder = "/ Buscar por nombre", id = "buscadorInteligente")

            with Horizontal(id = "contenedorTodo"):

                with Vertical(id = "columnaIzquierda"): 
                    with Horizontal(id = "exploradorPlay-Song"):
                        with self.ui.playlist:
                            yield Label("  Musica", classes = "txt")
                            if self.playlst.playlist: 
                                for playlst in self.playlst.playlist:
                                    yield Label("  " + playlst, classes = "txt")

                        with self.ui.musica:
                            if self.can.canciones:
                                for titulo, artista, duracion in self.can.canciones:
                                    nombreFinal = "  " + formateadorSong(titulo, duracion)
                                    yield Label(nombreFinal, classes = "txt")

                            else : 
                                yield Label("Sin canciones, por", classes = "txt")

                    with self.ui.progreso:
                        yield self.ui.barraProgreso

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
                        yield self.ui.barraVolumen


                    yield self.ui.barrs


    # EVENTOS

    # SE USA PARA CUANDO SE MONTA LA APLICACION
    def on_mount(self) -> None: 
        self.segundos = 0
        self.set_interval(1, self.tick)

    # PARA VER QUE SE ESCRIBE EN EL IMPUT
    def on_input_changed(self, event: Input.Changed) -> None: 
        if event.input.id == "buscadorInteligente":
            actualizarLista(self.ui, event.value)

    # PARA QUE SE MUEVA LA BARRA DE PROGRESO AUTOMATICAMENTE
    def tick(self) -> None:
        titulo, artista, duracion = self.can.canciones[self.actual]
        total = formateadorDuracion(duracion) 

        barra = self.ui.barraProgreso

        if barra.solto: 
            self.segundos = round(barra.progreso / 100 * total)
            barra.solto = False

        elif self.segundos < total: 
            self.segundos += 1

        barra.actualizar(self.segundos, total)
            

if __name__ == "__main__":
    app = Intefaz()
    app.run()
