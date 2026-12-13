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



def listSongs() -> None:
    pass
