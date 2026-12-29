from textual import events
from textual.widgets import Input

from config.funciones import actualizarLista, actualizarProgreso
from config.formateador import formateadorDuracion
from config.keybindings.bindings import SEQUENCES

class Management:

    # SE USA PARA CUANDO SE MONTA LA APLICACION
    def on_mount(self) -> None: 
        self.paneles = {
            "playlist": self.ui.playlist,
            "musica": self.ui.musica
        }
        self.panelActivo = "musica"
        self.indice = {
            "playlist": 0, 
            "musica": 0
        }
        self.ponerBarraSeleccion()

        self.segundos = 0
        self.set_interval(1, self.progreso)

    # PARA VER QUE SE ESCRIBE EN EL IMPUT
    def on_input_changed(self, event: Input.Changed) -> None: 
        if event.input.id == "buscadorInteligente":
            actualizarLista(self.ui, event.value)

    # PARA QUE SE MUEVA LA BARRA DE PROGRESO
    def progreso(self) -> None:
        actualizarProgreso(self)

    def filas(self, nombre: str) -> list: 
        lista = list(self.paneles[nombre].query(".txt"))
        return lista

    # PONE LA BARRA DE SELECCION 
    def ponerBarraSeleccion(self) -> None: 
        for nombre in self.paneles: 
            filas = self.filas(nombre)

            for numero in range(len(filas)): 
                fila = filas[numero]

                fila.remove_class("seleccionada")
                fila.remove_class("marcada")

                if numero == self.indice[nombre]:
                    if nombre == self.panelActivo: 
                        fila.add_class("seleccionada")

                    else:
                        fila.add_class("marcada")
