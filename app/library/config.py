import json
import os
import shutil
from pathlib import Path
from webbrowser import open_new


### Archivo encargado de la configuracion despues de la app se serrada
# - cancion en que la iba
# - minuto en la que se quedo
# -
#

# Ubicacion de la carpeta seleccionada
url = "app/.configure/state.json"


# estrucutura del archivo json
state = {
    "idMusic": 0,
    "minute": 0,
}


# validar existencia del archivo de configuracion y
def existFileConfigure() -> bool:
    file = Path(url)

    if file.exists():
        return True
    else:
        createArchiveConfigure()
        if file.exists():
            return False


# crear archivo de configuracion
def createArchiveConfigure() -> None:
    try:
        with open(url, "w", encoding="utf-8") as file:
            json.dump(state, file)
    except Exception as e:
        print("Error: ", e)


# actualizar sl estado del archivo
def updateState(idSong: int, minute) -> None:
    data = state

    data['idMusic'] = idSong
    data['minute'] = minute

    try:
        with open(url, "w", encoding="utf-8") as file:
            json.dump(data, file)
    except Exception as e:
        print("Error: ", e)
