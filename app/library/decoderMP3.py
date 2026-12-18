#from mutagen import ID3, TIT2
from app.library.extractMusic import rute
from mutagen.easyid3 import EasyID3

from mutagen.mp3 import MP3


class DecoderMP3:
    def __init__(self, rute) -> None:
        self.rute = "/home/jose/Downloads/musicaprueba/WhatsApp Audio 2026-12-12 at 11.20.42 AM.mp3"

        self.data = {
            "name": '',
            "artist": '',
            "duracion": 0
        }

    # extraer duracion del mp3
    def decoderMusic(self) -> None:
        audio = MP3(self.rute)
        self.data['duration'] = round((audio.info.length) / 60, 2)


    def prueba(self):
        audio = EasyID3(self.rute)
        print(dict(audio))
        diccionario = dict(audio)
        print(diccionario['title'])





prueba()
decoderMusic()
