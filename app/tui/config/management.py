from textual import events
from textual.widgets import Input

from config.funciones import actualizarLista, actualizarProgreso
from config.formateador import formateadorDuracion
from config.keybindings.bindings import SEQUENCES

class Management:

    # SE USA PARA CUANDO SE MONTA LA APLICACION
    def on_mount(self) -> None: 
        self.segundos = 0
        self.set_interval(1, self.progreso)

    # PARA VER QUE SE ESCRIBE EN EL IMPUT
    def on_input_changed(self, event: Input.Changed) -> None: 
        if event.input.id == "buscadorInteligente":
            actualizarLista(self.ui, event.value)

    # PARA QUE SE MUEVA LA BARRA DE PROGRESO
    def progreso(self) -> None:
        actualizarProgreso(self)
