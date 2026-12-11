#Reglas de desarrollo



##Puntos a segir: 
Para optener el mejor desempenio a la hora de la codificacion se deveran de segir las siguientes reglas de arquitectura:
    - app/ -> Todo el codigo completo de la aplicacino, no puede haber codigo de esta fuera
    - Docs/ -> Documentacion del oproyecto
    - player/ -> Esta carpeta etara encargada del estado actual del atudio (cancion, posicion, pausa, repetir/aleatorio)
    - library/ -> Esta acarpeta estara encargadad del escaneo de la carpeta proporcionada, lectura de metadatos, busquedas,    artista y playlist
    - queue/ -> Carpeta encargada del manejo de colas de reproduccion, agregar, quitar, reodenar, siguiente, anterior, y favoritos
    - tui/ -> Manejo de la interfaz de usuario, witgets, entre otros, unicamente interfaz
    - cli/ -> Punto de entrada a la app


##Reglas de escritura y nombrado de bariables
Para el correcto desarrollo y lectura de las varaibles se deveran de segir las siguientes regals
    - 1 -> Las varialbes simpre empiesan por letras y minuscula, ejemplo: **cancionReproducida** es una bariable correcta y bien escrita, sin envargo **CancionReproducida** esta mal escrita, devido a que rompe la regal numero uno, la varaible tiene que mepezar por una letra minuscula.
    - 2 -> A pezar de que el lenguaje lo permite, esta proibido el uso de guiones bajos en los nombres tanto de baraibles como de clases, para juntar 2 letras en una bariable se tiene que seguir la siguinete regla, si una varaible, calse, u estructura requere ser nombrada con 2 o mas palabras, la primera letra, de la siguiente bariable devera de ser mayudsucla, de la siguiente manera cancionReproducida y si el objeto requiere mas letras se sige la regla, cancionReproducidaAnteriormente.
    - 3 -> Nombrado de clases, una clase no cumple con la regla uno, pero si con la 2, el nombre de una clase siemper empieza por mayuscual, sin ecepcion **EstraerReproducibles** es el nombre de una clase bien escrito, sin embargo, **estraerReproducibles** la rompe a la regla ya espesificada. (Una funcion siempre empieza por minuscula y cumplen las reglas uno y 2).


##Mantenimiento de archivos
Un archivo no puede tener mas de una responsabilidad, ni ser mas grande a 150 o 200 lineas, a menos de que sea nesesario, pero es bueno preguntar si un archivo esta de verdad bien escrito si este pasa las 300 lineas, en distintos archivos de css o ui puede superarlos, simempre y cuando manejen una misma ventana o responsavilidad.

##Carpeta
