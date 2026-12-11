# Reglas de desarrollo

Reglas para mantener un desarrollo ordenado y compatible entre integrantes del equipo.

## Versión de Python
- Se utiliza **Python 3.15** gestionado mediante `pyenv` (y entorno virtual aislado para el proyecto).

## Dependencias
- `requirements.txt`: lista exacta de librerías de Python instaladas con `pip`. Toda librería nueva debe agregarse aquí.
- `system-dependencies.md`: paquetes o herramientas del sistema operativo (Linux) necesarios para ejecutar o compilar dependencias.
- Si ocurre un error por dependencias faltantes, revisa primero estos archivos antes de instalar cosas sueltas.

## Estructura de carpetas
- `app/`: código principal de la aplicación.
  - `app/player/`: estado de reproducción (canción actual, posición, pausa, repetir/aleatorio).
  - `app/library/`: escaneo de carpetas, metadatos, búsqueda, artistas y playlists.
  - `app/queue/`: cola de reproducción (agregar, quitar, reordenar, siguiente, anterior, favoritos).
  - `app/tui/`: interfaz de terminal, widgets y estilos visuales.
  - `app/cli/`: punto de entrada y argumentos de línea de comandos.
- `docs/`: documentación del proyecto.

## Nombrado de variables, funciones y clases
1. **Variables y funciones:** empiezan siempre con minúscula y usan *camelCase* (ejemplo: `cancionReproducida`, `cancionReproducidaAnteriormente`).
2. **Clases:** empiezan siempre con mayúscula y usan *PascalCase* (ejemplo: `ExtraerReproducibles`).
3. **Sin guiones bajos:** no se usan guiones bajos (`_`) en nombres de variables, funciones ni clases.

## Mantenimiento de archivos
- Cada archivo debe tener una sola responsabilidad clara.
- Procura mantener los archivos en torno a **150–200 líneas**; si un archivo supera las **300 líneas**, revisa si conviene dividirlo (salvo archivos de estilos/UI dedicados a una misma vista cuando se justifique).
