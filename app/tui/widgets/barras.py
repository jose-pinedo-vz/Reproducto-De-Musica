from textual.events import MouseDown, MouseMove, MouseUp
from textual.reactive import reactive
from textual.widget import Widget
from rich.text import Text

from config.eventos import actualizarPorcentajeBarra
from config.eventos import actualizarSegundosBarraProgreso

class BarraVolumen(Widget):
    ALLOW_SELECT = False

    volumen = reactive(100)
    arrastrando = False

    # ESTO NO ESTA PROBADO, SEGUN ESTO MIRA EL VOLUMEN Y LO CAMBIA EN TIEMPO REAL CADA QUE SE MUEVE CON LA BARRA
    # def watch_volumen(self, nuevo: int) -> None:
    #     self.app.mixer.set_volumen(nuevo / 100)

    def on_mouse_down(self, event: MouseDown) -> None:
        if event.button == 1:
            self.arrastrando = True
            self.capture_mouse()
            self.volumen = actualizarPorcentajeBarra(self.size.width, event.x)

    def on_mouse_move(self, event: MouseMove) -> None:
        if self.arrastrando:
            self.volumen = actualizarPorcentajeBarra(self.size.width, event.x)

    def on_mouse_up(self, event: MouseUp) -> None:
        if event.button == 1 and self.arrastrando:
            self.arrastrando = False
            self.release_mouse()

    def render(self) -> Text:
        ancho = self.size.width
        if ancho <= 0: 
            return Text("")

        txt = f"{self.volumen}%"
        txtCentrado = txt.center(ancho)
        anchoBarra = round(self.volumen / 100 * ancho)

        textoFinal = Text(txtCentrado)
        textoFinal.stylize("bold black on #00aa00", 0, anchoBarra)
        textoFinal.stylize("bold white on black", anchoBarra, ancho)

        return textoFinal

class BarraProgreso(Widget):

    ALLOW_SELECT = False

    progreso = reactive(0)
    arrastrando = False
    solto = False
    seg_actuales = reactive(0)
    seg_totales = reactive(0)

    def on_mouse_down(self, event: MouseDown) -> None: 
        if event.button == 1:
            self.arrastrando = True
            self.capture_mouse()
            self.progreso = actualizarPorcentajeBarra(self.size.width, event.x)

    def on_mouse_move(self, event: MouseMove) -> None:
        if self.arrastrando:
            self.progreso = actualizarPorcentajeBarra(self.size.width, event.x)

    def on_mouse_up(self, event: MouseUp) -> None:
        if event.button == 1 and self.arrastrando:
            self.arrastrando = False
            self.release_mouse()
            self.solto = True

    def actualizar(self, actuales: int, totales: int):
        if self.arrastrando: 
            return
        self.seg_actuales = actuales
        self.seg_totales = totales
        self.progreso = actualizarSegundosBarraProgreso(self.seg_actuales, self.seg_totales)

    def render(self) -> Text: 
        ancho = self.size.width
        if ancho <= 0: 
            return Text("")

        actual = f"{self.seg_actuales // 60:02d}:{self.seg_actuales % 60:02d}"
        total = f"{self.seg_totales // 60:02d}:{self.seg_totales % 60:02d}"
        txtCentrado = f"{actual} | {total}".center(ancho)
        anchoBarra = round(self.progreso / 100 * ancho)

        textoFinal = Text(txtCentrado)
        textoFinal.stylize("bold black on #00aa00", 0, anchoBarra)
        textoFinal.stylize("bold white on black", anchoBarra, ancho)

        return textoFinal
