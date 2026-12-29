# Variables del jugador y relación con Tifa
default nombre_jugador = "Estudiante"
default gusto_jugador = ""
default afinidad_tifa = 0

# Control de qué lugares ya visitaste
default visito_cafeteria = False
default visito_biblioteca = False
default visito_patio = False


label start:
    scene bg fuera uni with dissolve
    play music "audio/Mii Maker - Main Theme - Nintendo 3DS.mp3" fadein 1.0

    show tifa_feliz at center with moveinleft

    Tifa "¡Hola! ¡Bienvenido al campus!"
    Tifa "Soy Tifa, y al parecer hoy me tocó ser tu guía oficial de la universidad."

    hide tifa_feliz
    show tifa_neutra at center

    Tifa "Antes de entrar y enseñarte todo, debería saber con quién estoy hablando, ¿no?"

    # Pedir el nombre del jugador
    python:
        nombre_jugador = renpy.input("¿Cómo te llamas?", length=20)
        nombre_jugador = nombre_jugador.strip()
        if not nombre_jugador:
            nombre_jugador = "Estudiante"

    hide tifa_neutra
    show tifa_feliz at center

    Tifa "¡Mucho gusto, [nombre_jugador]! Buen nombre, fácil de recordar."
    Tifa "Acompáñame al pasillo principal y tú decides por dónde empezamos."

    jump menu_explorar


# ==========================================================
# MENÚ PRINCIPAL DE EXPLORACIÓN (En el pasillo)
# ==========================================================
label menu_explorar:
    play sound "audio/oxidvideos-transition-sfx-2-409073.mp3"
    scene bg pasillo with dissolve
    show tifa_feliz at center with dissolve

    # Si ya visitó los 3 lugares, pasa directo al cierre
    if visito_cafeteria and visito_biblioteca and visito_patio:
        Tifa "¡Vaya! Ya conoces todos los lugares importantes del campus."
        jump fin_tour

    Tifa "Entonces, [nombre_jugador]... ¿a dónde te gustaría ir primero?"

    menu:
        "Ir a la cafetería" if not visito_cafeteria:
            $ visito_cafeteria = True
            jump ir_cafeteria

        "Ir a la biblioteca" if not visito_biblioteca:
            $ visito_biblioteca = True
            jump ir_biblioteca

        "Ir al patio central" if not visito_patio:
            $ visito_patio = True
            jump ir_patio

        "Ya es suficiente por ahora, vamos a terminar el recorrido" if (visito_cafeteria or visito_biblioteca or visito_patio):
            jump fin_tour


# ==========================================================
# ESCENA: CAFETERÍA
# ==========================================================
label ir_cafeteria:
    play sound "audio/oxidvideos-transition-sfx-2-409073.mp3"
    scene bg cafeteria with dissolve
    show tifa_feliz at center with moveinleft

    Tifa "¡Bienvenido a la cafetería! Aquí es donde pasa todo el chisme y donde muchos vienen a recargar energía."
    Tifa "Oye, ya que estamos aquí... dime algo para irte conociendo mejor."

    menu:
        Tifa "¿Qué sueles pedir cuando tienes un rato libre entre clases?"

        "Un café bien cargado para aguantar el día.":
            $ afinidad_tifa += 2
            $ gusto_jugador = "cafe"
            show tifa_feliz at center
            Tifa "¡Choca esos cinco! Sin café yo tampoco funciono en la primera hora."

        "Algo dulce o un snack rápido mientras platico con amigos.":
            $ afinidad_tifa += 1
            $ gusto_jugador = "social"
            hide tifa_feliz
            show tifa_neutra at center
            Tifa "Buena elección. Aunque ten cuidado, si te sientas en esa mesa de allá con las del comité, no te dejan ir en una hora."

        "La verdad casi no vengo a la cafetería, prefiero traer algo de casa.":
            $ afinidad_tifa -= 1
            hide tifa_feliz
            show tifa_triste at center
            Tifa "Oh... qué responsable. Bueno, al menos ya sabes dónde comprar agua o algo rápido si un día se te olvida."

    hide tifa_triste
    hide tifa_neutra
    show tifa_feliz at center with dissolve
    Tifa "Volvamos al pasillo para ver a dónde más vamos."

    jump menu_explorar


# ==========================================================
# ESCENA: BIBLIOTECA
# ==========================================================
label ir_biblioteca:
    play sound "audio/oxidvideos-transition-sfx-2-409073.mp3"
    scene bg biblioteca with dissolve
    show tifa_neutra at center with moveinleft

    Tifa "Shhh... llegamos a la biblioteca. El único lugar donde todos fingen que están concentrados mientras ven videos en su laptop."
    Tifa "Aunque te confieso que en esas mesas junto a la ventana nadie molesta. A veces me escapo aquí cuando me canso de tanto ruido."

    menu:
        Tifa "¿Y tú qué prefieres hacer cuando buscas un lugar tranquilo?"

        "Leer, adelantar tareas o investigar temas que me interesan.":
            $ afinidad_tifa += 2
            $ gusto_jugador = "estudio"
            hide tifa_neutra
            show tifa_feliz at center
            Tifa "Qué buen hábito, [nombre_jugador]. Igual luego te pido consejos para no dejar todo a última hora."

        "Escuchar música con audífonos y despejar la mente.":
            $ afinidad_tifa += 2
            hide tifa_neutra
            show tifa_feliz at center
            Tifa "¡Me encanta hacer eso! Es lo mejor para desconectarse un rato de las clases."

        "La verdad me da sueño tanto silencio.":
            $ afinidad_tifa -= 1
            hide tifa_neutra
            show tifa_triste at center
            Tifa "Jaja, bueno, al menos eres sincero. Tratemos de no hablar tan fuerte antes de que nos regañen."

    hide tifa_triste
    hide tifa_neutra
    show tifa_feliz at center with dissolve
    Tifa "Regresemos al pasillo."

    jump menu_explorar


# ==========================================================
# ESCENA: PATIO CENTRAL
# ==========================================================
label ir_patio:
    play sound "audio/oxidvideos-transition-sfx-2-409073.mp3"
    scene bg patio with dissolve
    show tifa_feliz at center with moveinleft

    Tifa "¡Me encanta el patio central! Aquí siempre hay movimiento, gente practicando deportes o probando proyectos en sus clubes."
    Tifa "Hablando de eso, ¿tú qué haces en tu tiempo libre?"

    menu:
        Tifa "¿Cuál de estos pasatiempos va más contigo?"

        "Los videojuegos, el arte o proyectos creativos.":
            $ afinidad_tifa += 2
            $ gusto_jugador = "creativo"
            show tifa_feliz at center
            Tifa "¡¿En serio?! Qué genial... digo, suena súper interesante."
            Tifa "En aquel edificio se juntan los de diseño y programación. Luego te enseño algo que estuve dibujando, si prometes no reírte."

        "Salir con amigos, la música o simplemente pasar el rato.":
            $ afinidad_tifa += 2
            $ gusto_jugador = "social"
            show tifa_feliz at center
            Tifa "¡Sabía que te iba a caer bien esta zona! Aquí es donde se arma el mejor ambiente."

        "Nada en especial, solo vengo a sobrevivir el semestre.":
            $ afinidad_tifa -= 1
            hide tifa_feliz
            show tifa_triste at center
            Tifa "Uy, qué ánimo... pero bueno, ojalá este semestre te encuentres algo que te motive, [nombre_jugador]."

    hide tifa_triste
    hide tifa_neutra
    show tifa_feliz at center with dissolve
    Tifa "Vamos de vuelta al pasillo."

    jump menu_explorar


# ==========================================================
# CIERRE DEL RECORRIDO
# ==========================================================
label fin_tour:
    play sound "audio/oxidvideos-transition-sfx-2-409073.mp3"
    scene bg pasillo with dissolve
    show tifa_feliz at center with dissolve

    Tifa "¡Y bueno, [nombre_jugador]! Ese fue el tour oficial."

    if afinidad_tifa >= 4:
        Tifa "La verdad pensé que este recorrido iba a ser un trámite aburrido, pero me cayó súper bien platicar contigo."
        Tifa "Nos vemos en el descanso, ¿trato hecho?"
    elif afinidad_tifa >= 1:
        Tifa "No estuvo nada mal el paseo. Ya sabes dónde encontrarme si ocupas ayuda con alguna clase."
    else:
        hide tifa_feliz
        show tifa_neutra at center
        Tifa "Bueno, ya te ubicas mejor. Te dejo para que sigas explorando por tu cuenta."

    hide tifa_feliz
    hide tifa_neutra
    with moveoutright
    stop music fadeout 1.5

    "Tifa se despide con la mano y sigue su camino. El campus ya no se siente tan desconocido."
    "Es hora de ir a tu primera clase..."

    jump entrada_salon
