from textual.app import App, ComposeResult
from textual.containers import Container, Vertical, Horizontal
from textual.widgets import Label, Button


class PySong(App):
    
    CSS_PATH = "tcss/style.tcss"

    def compose(self) -> ComposeResult:

        #PANTALLA PRINCIPAL

        #BUSCAR
        buscar = Container(id = "buscarContainer")
        buscar.border_title = "Search"

        #PLAYLIST
        playlist = Container(id = "playlistContainer")
        playlist.border_title = "Playlist"

        #SONGS
        musica = Container(id = "musicaContainer")
        musica.border_title = "Songs"

        #PLAYING
        playing = Container(id = "playingContainer")
        playing.border_title = "Playing"

        #VOLUMEN
        volumen = Container(id = "volumenContainer")
        volumen.border_title = "Volume"

        #PROGRESO
        progreso = Container(id = "progresoContainer")
        progreso.border_title = "Progress"

        #Barras
        barrs = Container(id = "barrasContainer")
        barrs.border_title = "Barrs"

        #BOTONES
        atras = Button("󰒫", id = "atrasButton")
        play = Button("", id = "playButton")
        siguiente = Button("󰒬", id = "siguienteButton")
        repetir = Button("󰑖", id = "repetirButton")


        #ACOMODO

        with Vertical(id = "pantallaPrincipal"):
            with buscar:
                yield Label("/", classes = "txt")

            with Horizontal(id = "contenedorTodo"):

                with Vertical(id = "columnaIzquierda"): 
                    with Horizontal(id = "exploradorPlay-Song"):
                        with playlist:
                            yield Label("Music", classes = "txt")
                            yield Label("Music 1", classes = "txt")
                            yield Label("Music 2", classes = "txt")
                            yield Label("Music 3", classes = "txt")
                        with musica:
                            yield Label("Unknown .......................................................................................................... 00:00", classes = "txt")
                            yield Label("Unknown .......................................................................................................... 00:00", classes = "txt")
                            yield Label("Unknown .......................................................................................................... 00:00", classes = "txt")
                            yield Label("Unknown .......................................................................................................... 00:00", classes = "txt")
                            yield Label("Unknown .......................................................................................................... 00:00", classes = "txt")
                            yield Label("Unknown .......................................................................................................... 00:00", classes = "txt")
                            yield Label("Unknown .......................................................................................................... 00:00", classes = "txt")

                    with progreso:
                        yield Label("00:00  |  00:00", classes = "txt")

                    with Horizontal(id = "botones"):
                        yield atras
                        yield play
                        yield siguiente
                        yield repetir


                with Vertical(id = "columnaDerecha"):
                    with playing:
                        yield Label("Name: Unknown", classes = "txt")
                        yield Label("Artist: Unknown", classes = "txt")
                        yield Label("Duration: Unknown", classes = "txt")
                        yield Label("Image: ", classes = "txt")

                    with volumen:
                        yield Label("30%", classes = "txt")

                    yield barrs

if __name__ == "__main__":
    app = PySong()
    app.run()
