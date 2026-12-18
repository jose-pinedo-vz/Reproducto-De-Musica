#from mutagen import ID3, TIT2
from logging import exception

from mutagen.easyid3 import EasyID3
from mutagen.mp3 import MP3
from pathlib import Path


# datos y metadatos de la cancion
class DecoderMP3:
    def __init__(self, rute) -> None:
        self.rute = "/home/jose/Downloads/musicaprueba/Cray Dalton - El poder (Soy como la paz mental) (Video Oficial) [g6LsAmHCmvE].mp3"

        self.data = {
            "name": '',
            "artist": '',
            "duration": 0
        }

    # extraer duracion del mp3
    def duration(self) -> None:
        audio = MP3(self.rute)
        try:
            self.data['duration'] = round((audio.info.length) / 60, 2)
        except (AttributeError, TypeError):
            self.data['duration'] = 0;
        except Exception as e:
            self.data['duration'] = 0;
            print("Error: ", e)

    # Nombre de la cancion
    def name(self):
        audio = EasyID3(self.rute)
        diccionario = dict(audio)
        try:
            self.data['name'] = diccionario['title'][0]
        except KeyError:
            name = Path(self.rute).stem
            self.data['name'] = name
        except Exception as e:
            print("Error: ", e)

    # artista
    def artist(self):
        audio = EasyID3(self.rute)
        diccionario = dict(audio)
        try:
            self.data['artist'] = diccionario['artist'][0]
        except KeyError:
            self.data['artist'] = "Sin artista"

    def getData(self) -> dict:
        return self.data



obj = DecoderMP3("")
obj.name()
obj.artist()
obj.duration()
print(obj.getData())
