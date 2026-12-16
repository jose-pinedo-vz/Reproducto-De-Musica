from pathlib import Path
from textual.containers import Container
from textual.widgets import Button

class Widgets: 

    def __init__(self) -> None: 
        #PANTALLA PRINCIPAL

        #BUSCAR
        self.buscar = Container(id = "buscarContainer")
        self.buscar.border_title = "Search"

        #PLAYLIST
        self.playlist = Container(id = "playlistContainer")
        self.playlist.border_title = "Playlist"

        #SONGS
        self.musica = Container(id = "musicaContainer")
        self.musica.border_title = "Songs"

        #PLAYING
        self.playing = Container(id = "playingContainer")
        self.playing.border_title = "Playing"

        #IMAGEN PARA EL PLAYING
        self.rutaImagen = str(Path("~/User/user.jpg").expanduser())

        #VOLUMEN
        self.volumen = Container(id = "volumenContainer")
        self.volumen.border_title = "Volume"

        #PROGRESO
        self.progreso = Container(id = "progresoContainer")
        self.progreso.border_title = "Progress"

        #Barras
        self.barrs = Container(id = "barrasContainer")
        self.barrs.border_title = "Barrs"

        #BOTONES
        self.atras = Button("󰒫", id = "atrasButton")
        self.play = Button("", id = "playButton")
        self.siguiente = Button("󰒬", id = "siguienteButton")
        self.repetir = Button("󰑖", id = "repetirButton")

        #CANCIONES
        self.canciones = [
            ("Tus ojos", "junior h", "04:00"), 
            # ("Die with me", "bruno mars","04:01"), 
            # ("esto es para ver cuantos puntos se ponen ya que son muchos para que esto lo pueda ver bien", "no hay", "00:01")
        ]
