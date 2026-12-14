from ast import ExceptHandler
import json
from pathlib import Path
from tabnanny import filename_only
from webbrowser import open_new

# archivo de arhivo de configuracion
# /home/jose/Downloads/musicaprueba/

# ruta
rute = "app/.configure/rute.json"

# structure
structure = {
    "rute": ""
}

# creacion del archivo json
def creteFile() -> None:
    try:
        with open(rute, "w", encoding="utf-8") as file:
            json.dump(structure, file)
    except Exception as e:
        print("Error: ", e)


#actualizar la carpeta donde se hibica la musica
def updateRute(newRute: str) -> None:
    try:
        data = structure
        data['rute'] = newRute
        with open(rute, "w", encoding="utf-8") as file:
            json.dump(data, file)
    except Exception as e:
        print("Error: ", e)



# Lista de todas las canciones encontradas asi como demas datos
def listSongs() -> list:
    # ruta de la musica
    data = {}
    try:
        with open(rute, "r") as file:
            data = json.load(file)

    except Exception as e:
        print("Error: ", e)

    # extraer muscia
    dir = Path(data['rute'])
    files = list(dir.glob("*.mp3"))

    # limpiar rutas
    rutes = []
    for e in files:
        rutes.append(str(e))

    return rutes

# creteFile()
# updateRute("/home/jose/Downloads/musicaprueba/")
listSongs()
