from textual.app import App, ComposeResult
from textual.containers import Container, Vertical, Horizontal
from textual.widgets import Label
from textual_image.widget import Image
from config.formateador import formateadorSong
from widgets.Widgets import Widgets


class Intefaz(App):
    
    CSS_PATH = "tcss/style.tcss"

    def compose(self) -> ComposeResult:

        ui = Widgets()

        #ACOMODO

        with Vertical(id = "pantallaPrincipal"):
            with ui.buscar:
                yield Label("/", classes = "txt")

            with Horizontal(id = "contenedorTodo"):

                with Vertical(id = "columnaIzquierda"): 
                    with Horizontal(id = "exploradorPlay-Song"):
                        with ui.playlist:
                            yield Label("  Music", classes = "txt")
                            yield Label("  Music 1", classes = "txt")
                            yield Label("  Music 2", classes = "txt")
                            yield Label("  Music 3", classes = "txt")
                        with ui.musica:
                            if ui.canciones:
                                for titulo, artista, duracion in ui.canciones:
                                    nombre_final = "  " + formateadorSong(titulo, duracion)
                                    yield Label(nombre_final, classes = "txt")

                            else : 
                                yield Label("  Unknown .......................................................................................................... 00:00", classes = "txt")

                    with ui.progreso:
                        yield Label("00:00  |  00:00", classes = "txt")

                    with Horizontal(id = "botones"):
                        yield ui.atras
                        yield ui.play
                        yield ui.siguiente
                        yield ui.repetir


                with Vertical(id = "columnaDerecha"):
                    with ui.playing:
                        if ui.canciones:
                            for titulo, artista, duracion in ui.canciones:
                                yield Label(f"Name: {titulo}", classes = "txt")
                                yield Label(f"Artist: {artista}", classes = "txt")
                                yield Label(f"Duration: {duracion}", classes = "txt")
                                yield Label("Image: ", classes = "txt")
                                yield Image(ui.rutaImagen, id = "imagen")

                        else: 
                            yield Label("Name: Unknown", classes = "txt")
                            yield Label("Artist: Unknown", classes = "txt")
                            yield Label("Duration: Unknown", classes = "txt")
                            yield Label("Image: ", classes = "txt")
                            yield Image(ui.rutaImagen, id = "imagen")

                    with ui.volumen:
                        yield Label("30%", classes = "txt")

                    yield ui.barrs

if __name__ == "__main__":
    app = Intefaz()
    app.run()
