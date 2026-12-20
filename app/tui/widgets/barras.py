from textual.events import MouseDown, MouseMove, MouseUp
from textual.reactive import reactive
from textual.widget import Widget
from rich.text import Text

from config.eventos import actualizarPorcentajeBarraVolumen

class Bars(Widget):
    ALLOW_SELECT = False

    porcentaje = reactive(100)
    arrastrando = False

    def on_mouse_down(self, event: MouseDown) -> None:
        if event.button == 1:
            self.arrastrando = True
            self.capture_mouse()
            self.porcentaje = actualizarPorcentajeBarraVolumen(self.size.width, event.x)

    def on_mouse_move(self, event: MouseMove) -> None:
        if self.arrastrando:
            self.porcentaje = actualizarPorcentajeBarraVolumen(self.size.width, event.x)

    def on_mouse_up(self, event: MouseUp) -> None:
        if event.button == 1 and self.arrastrando:
            self.arrastrando = False
            self.release_mouse()

    def render(self) -> Text:
        ancho = self.size.width
        if ancho <= 0: 
            return Text("")

        txt = f"{self.porcentaje}%"
        linea = txt.center(ancho)
        llenos = round(self.porcentaje / 100 * ancho)

        textoFinal = Text(linea)
        textoFinal.stylize("bold black on #00aa00", 0, llenos)
        textoFinal.stylize("bold white on black", llenos, ancho)

        return textoFinal
