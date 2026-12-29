# Variable de relación con Nikki
default afinidad_nikki = 0

label entrada_salon:
    # Transición al salón con sonido
    play sound "audio/oxidvideos-transition-sfx-2-409073.mp3"
    scene bg salon with dissolve

    "El salón todavía está medio vacío. Huele a marcadores nuevos y a aire acondicionado demasiado frío."
    "En la esquina del fondo ves a una chica encorvada sobre su cuaderno, con audífonos puestos y una pequeña consola retro asomándose de su mochila."
    "Parece totalmente perdida en su mundo, evitando hacer contacto visual con cualquiera que entra."

    show nikki_neutra at center with moveinright

    "Te acercas al asiento vacío junto a ella y decides romper el hielo."

    menu:
        "Disculpa, ¿está ocupado este lugar?":
            $ afinidad_nikki += 1
            "Ella da un pequeño brinco al escucharte, se quita un audífono lentamente y baja la mirada."
            Nikki "Ah... n-no. Está libre."
            Nikki "Si quieres sentarte... no hay problema."

        "Oye, me gustó la consola que traes en la mochila. ¿Juegas algo retro?":
            $ afinidad_nikki += 2
            hide nikki_neutra
            show nikki_feliz at center
            "Se sobresalta ligeramente, se quita un audífono y abre un poco los ojos, sorprendida de que lo notaras."
            Nikki "¿Eh? Oh... s-sí. Es que... a veces las clases se ponen aburridas y prefiero jugar clásicos en lugar de hablar con la gente."

        "¡Hola! Soy [nombre_jugador], el nuevo. ¿Cómo te llamas?":
            $ afinidad_nikki -= 1
            hide nikki_neutra
            show nikki_triste at center
            "Se encoge un poco en su silla, visiblemente incómoda con tanta energía de golpe."
            Nikki "Uh... h-hola. Soy Nikki."
            Nikki "Perdón, es que... no soy muy buena platicando con personas nuevas."

    # Transición a la plática con Nikki
    hide nikki_feliz
    hide nikki_triste
    show nikki_neutra at center with dissolve

    "Te sientas junto a ella. Al notar que en su cuaderno no hay apuntes de la clase, sino párrafos escritos a mano y un boceto algo tétrico en la esquina, decides preguntar."

    menu:
        "¿Qué estás escribiendo? Parece una historia de terror.":
            $ afinidad_nikki += 2
            hide nikki_neutra
            show nikki_feliz at center
            "Nikki se sonroja un poco y cierra el cuaderno a medias, aunque se nota que le dio gusto que preguntaras."
            Nikki "B-bueno... es solo un fanfic de creepypasta."
            Nikki "Me gusta leer historias raras de videojuegos malditos y escribir mis propias versiones... aunque la mayoría de la gente piensa que es raro."

        "No quiero ser chismoso, solo pasaba a saludar.":
            $ afinidad_nikki += 1
            hide nikki_neutra
            show nikki_neutra at center
            Nikki "Gracias... aprecio que no invadas mi espacio."
            Nikki "Casi todos en este salón hablan demasiado fuerte."

        "¿Por qué no tienes apuntes? ¿Esas cosas no son pérdida de tiempo?":
            $ afinidad_nikki -= 2
            hide nikki_neutra
            show nikki_enojada at center
            "Nikki frunce el ceño, cierra su cuaderno de golpe y te lanza una mirada seca."
            Nikki "Para ti será pérdida de tiempo. A mí me ayuda a no volverme loca con tanta gente alrededor."
            Nikki "Mejor concéntrate en tu libreta y déjame en paz."

    # Si hubo buena afinidad, se abre un poco más contigo
    if afinidad_nikki >= 3:
        hide nikki_neutra
        hide nikki_enojada
        show nikki_feliz at center with dissolve
        Nikki "Oye... [nombre_jugador]. Si algún día te interesa hablar de juegos retro o leer algún creepypasta bueno, búscame en el descanso."
        Nikki "Normalmente prefiero estar sola, pero... no me caíste mal."

    # Pequeña aparición de Audrey para preparar su escena
    hide nikki_feliz
    hide nikki_neutra
    hide nikki_enojada
    show nikki_neutra at left with move
    show audrey_neutra at right with moveinright

    Audrey "¿Hablando con los del fondo? Qué valiente, chico nuevo."
    Audrey "Más te vale llevar un buen ritmo en esta clase si no quieres quedarte atrás."

    hide audrey_neutra with moveoutright
    hide nikki_neutra with moveoutleft

    "El timbre suena y el salón se llena de golpe. Tu primera clase está por comenzar."

    return
