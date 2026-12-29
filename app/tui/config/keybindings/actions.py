# TODOS LOS ACTION_ DEBEN DE IR AQUI 

class Action:

    def action_mover(self, cant: int) -> None:
        filas = self.filas(self.panelActivo)
        if len(filas) == 0:
            return 

        nuevo = self.indice[self.panelActivo] + cant

        if nuevo < 0: 
            nuevo = 0
        if nuevo > len(filas) - 1:
            nuevo = len(filas) - 1

        self.indice[self.panelActivo] = nuevo 
        self.ponerBarraSeleccion()
        filas[nuevo].scroll_visible(animate = False)

    def action_ir(self, lugar: str) -> None: pass
    def action_reproducir(self) -> None: pass
    def action_pausa(self) -> None: pass
    def action_anterior(self) -> None: pass
    def action_siguiente(self) -> None: pass
    def action_cortar(self) -> None: pass
    def action_pegar(self) -> None: pass
    def action_renombrar(self) -> None: pass
    def action_seleccionar_linea(self) -> None: pass

    def action_buscar(self) -> None:
        self.query_one("#buscadorInteligente").focus()

    def action_salir_buscar(self) -> None: 
        buscador = self.query_one("#buscadorInteligente")
        buscador.value = ""
        self.set_focus(None)

    def action_pestaña(self, cant: int) -> None: pass
    def action_panel(self, lugar: str) -> None: pass
    def action_eliminar(self) -> None: pass
    def action_copiar(self) -> None: pass
    def action_crear_carpeta(self) -> None: pass
