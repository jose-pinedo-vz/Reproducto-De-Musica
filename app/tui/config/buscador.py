from examples.canciones import Canciones

songs = Canciones()

# BUSCA LO QUE SE PONE EN EL INPUT
def buscar(textoEscrito: str) -> list:

    txtBuscar = textoEscrito.strip().lower()
    resultados = []

    for titulo, artista, duracion in songs.canciones:
        tituloMin = titulo.lower()

        if txtBuscar in tituloMin: 
            musica = (titulo, artista, duracion)
            resultados.append(musica)

    return resultados
