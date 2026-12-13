from _typeshed import Self
import threading
from warnings import catch_warnings
from pipewire_python.controller import Controller


# reproducir cancion usando pipewire
class ReproduceSong:
    # crear hilo de reproduccion
    def __init__(self) -> None:
        try:
            self.h = threading.Thread(target=self.playSong)
            self.h.start()
            self.h.join()


        except Exception as e:
            print("Error: ", e)

    # crear hilo de reproduccion
    def playSong(self) -> None:
        c = Controller()
        try:

            c.set_config(
                rate=384000,
                _format='f64',
                volume=0.50,
                quality=4
            )

            c.playback(audio_filename="/home/jose/Downloads/musicaprueba/WhatsApp Audio 2026-12-12 at 11.20.09 AM.mp3")
        except Exception as e:
            print("Error: ", e)

    # pausar
    def pause(self) -> None:
        self.h.acquire()

    # continuar
    def continueFuncion(self) -> None:
        self.h.release()


    # bajar volumen
    def lowerFunction(self) -> None:
        pass








playSong()
