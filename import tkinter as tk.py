import tkinter as tk
import random
import os


# =========================================================
# CONFIGURACIÓN
# =========================================================

ventana = tk.Tk()
ventana.title("Mini Arcade")
ventana.geometry("700x550")
ventana.resizable(False, False)

# Colores
FONDO = "#151515"
PANEL = "#222222"
TEXTO = "#FFFFFF"
BOTON = "#333333"
VERDE = "#2ecc71"
ROJO = "#e74c3c"
AZUL = "#3498db"
AMARILLO = "#f1c40f"

ventana.configure(bg=FONDO)


# =========================================================
# SISTEMA DE PUNTOS Y ESTADÍSTICAS
# =========================================================

puntos = 0
partidas = 0
victorias = 0
derrotas = 0
empates = 0

record = 0


# Cargar récord
if os.path.exists("record.txt"):
    try:
        with open("record.txt", "r") as archivo:
            record = int(archivo.read())
    except:
        record = 0


def guardar_record():
    global record

    if puntos > record:
        record = puntos

        with open("record.txt", "w") as archivo:
            archivo.write(str(record))


def sumar_puntos(cantidad):
    global puntos
    puntos += cantidad
    guardar_record()


def limpiar_ventana():
    for widget in ventana.winfo_children():
        widget.destroy()


def boton_menu():
    return tk.Button(
        ventana,
        text="← Volver al menú",
        command=menu_principal,
        bg=BOTON,
        fg=TEXTO,
        font=("Arial", 12),
        width=20
    )


# =========================================================
# MENÚ PRINCIPAL
# =========================================================

def menu_principal():

    limpiar_ventana()

    titulo = tk.Label(
        ventana,
        text="🎮 MINI ARCADE",
        bg=FONDO,
        fg=TEXTO,
        font=("Arial", 30, "bold")
    )

    titulo.pack(pady=25)

    subtitulo = tk.Label(
        ventana,
        text="Elige un juego",
        bg=FONDO,
        fg="#aaaaaa",
        font=("Arial", 15)
    )

    subtitulo.pack(pady=5)

    tk.Button(
        ventana,
        text="✊ Piedra, Papel o Tijera",
        command=piedra_papel_tijera,
        bg=BOTON,
        fg=TEXTO,
        font=("Arial", 14),
        width=30
    ).pack(pady=8)

    tk.Button(
        ventana,
        text="🔢 Adivina el Número",
        command=adivina_numero,
        bg=BOTON,
        fg=TEXTO,
        font=("Arial", 14),
        width=30
    ).pack(pady=8)

    tk.Button(
        ventana,
        text="🐍 Snake",
        command=snake_game,
        bg=BOTON,
        fg=TEXTO,
        font=("Arial", 14),
        width=30
    ).pack(pady=8)

    tk.Button(
        ventana,
        text="❌ Tres en Raya",
        command=tres_en_raya,
        bg=BOTON,
        fg=TEXTO,
        font=("Arial", 14),
        width=30
    ).pack(pady=8)

    tk.Button(
        ventana,
        text="🏆 Estadísticas",
        command=estadisticas,
        bg=BOTON,
        fg=TEXTO,
        font=("Arial", 14),
        width=30
    ).pack(pady=8)

    tk.Button(
        ventana,
        text="❌ Salir",
        command=ventana.destroy,
        bg=ROJO,
        fg=TEXTO,
        font=("Arial", 14),
        width=30
    ).pack(pady=8)

    marcador = tk.Label(
        ventana,
        text=f"Puntos: {puntos}     Récord: {record}",
        bg=FONDO,
        fg=AMARILLO,
        font=("Arial", 14, "bold")
    )

    marcador.pack(pady=15)


# =========================================================
# PIEDRA PAPEL TIJERA
# =========================================================

def piedra_papel_tijera():

    limpiar_ventana()

    tk.Label(
        ventana,
        text="✊ Piedra, Papel o Tijera",
        bg=FONDO,
        fg=TEXTO,
        font=("Arial", 25, "bold")
    ).pack(pady=25)

    resultado = tk.Label(
        ventana,
        text="Elige una opción",
        bg=FONDO,
        fg=TEXTO,
        font=("Arial", 16)
    )

    resultado.pack(pady=20)

    def jugar(eleccion):

        global partidas, victorias, derrotas, empates

        opciones = ["Piedra", "Papel", "Tijera"]

        computadora = random.choice(opciones)

        if eleccion == computadora:

            mensaje = "🤝 ¡Empate!"
            empates += 1
            sumar_puntos(1)

        elif (
            (eleccion == "Piedra" and computadora == "Tijera")
            or
            (eleccion == "Papel" and computadora == "Piedra")
            or
            (eleccion == "Tijera" and computadora == "Papel")
        ):

            mensaje = "🎉 ¡Ganaste!"
            victorias += 1
            sumar_puntos(3)

        else:

            mensaje = "💀 Perdiste"
            derrotas += 1

        partidas += 1

        resultado.config(
            text=f"Tú: {eleccion}\n"
                 f"Computadora: {computadora}\n\n"
                 f"{mensaje}\n\n"
                 f"Puntos: {puntos}"
        )

    tk.Button(
        ventana,
        text="✊ Piedra",
        command=lambda: jugar("Piedra"),
        bg=BOTON,
        fg=TEXTO,
        font=("Arial", 14),
        width=20
    ).pack(pady=5)

    tk.Button(
        ventana,
        text="📄 Papel",
        command=lambda: jugar("Papel"),
        bg=BOTON,
        fg=TEXTO,
        font=("Arial", 14),
        width=20
    ).pack(pady=5)

    tk.Button(
        ventana,
        text="✂️ Tijera",
        command=lambda: jugar("Tijera"),
        bg=BOTON,
        fg=TEXTO,
        font=("Arial", 14),
        width=20
    ).pack(pady=5)

    boton_menu().pack(pady=20)


# =========================================================
# ADIVINA EL NÚMERO
# =========================================================

def adivina_numero():

    limpiar_ventana()

    numero_secreto = random.randint(1, 100)
    intentos = 0

    tk.Label(
        ventana,
        text="🔢 Adivina el Número",
        bg=FONDO,
        fg=TEXTO,
        font=("Arial", 25, "bold")
    ).pack(pady=25)

    tk.Label(
        ventana,
        text="Estoy pensando en un número del 1 al 100",
        bg=FONDO,
        fg=TEXTO,
        font=("Arial", 14)
    ).pack(pady=10)

    entrada = tk.Entry(
        ventana,
        font=("Arial", 18),
        justify="center"
    )

    entrada.pack(pady=10)

    resultado = tk.Label(
        ventana,
        text="Escribe un número",
        bg=FONDO,
        fg=TEXTO,
        font=("Arial", 14)
    )

    resultado.pack(pady=15)

    contador = tk.Label(
        ventana,
        text="Intentos: 0",
        bg=FONDO,
        fg=AMARILLO,
        font=("Arial", 13)
    )

    contador.pack()

    def comprobar():

        nonlocal intentos

        try:
            numero = int(entrada.get())

        except ValueError:
            resultado.config(
                text="❌ Escribe un número válido",
                fg=ROJO
            )
            return

        intentos += 1

        contador.config(
            text=f"Intentos: {intentos}"
        )

        if numero < numero_secreto:

            resultado.config(
                text="⬆️ Demasiado bajo",
                fg=AZUL
            )

        elif numero > numero_secreto:

            resultado.config(
                text="⬇️ Demasiado alto",
                fg=ROJO
            )

        else:

            puntos_ganados = max(1, 11 - intentos)

            sumar_puntos(puntos_ganados)

            resultado.config(
                text=f"🎉 ¡Correcto!\n"
                     f"El número era {numero_secreto}\n"
                     f"+{puntos_ganados} puntos",
                fg=VERDE
            )

            boton.config(state="disabled")

    boton = tk.Button(
        ventana,
        text="Adivinar",
        command=comprobar,
        bg=BOTON,
        fg=TEXTO,
        font=("Arial", 14),
        width=20
    )

    boton.pack(pady=10)

    boton_menu().pack(pady=20)


# =========================================================
# SNAKE
# =========================================================

def snake_game():

    limpiar_ventana()

    tk.Label(
        ventana,
        text="🐍 Snake",
        bg=FONDO,
        fg=TEXTO,
        font=("Arial", 25, "bold")
    ).pack(pady=10)

    canvas = tk.Canvas(
        ventana,
        width=500,
        height=350,
        bg="black"
    )

    canvas.pack()

    score_label = tk.Label(
        ventana,
        text="Puntos: 0",
        bg=FONDO,
        fg=AMARILLO,
        font=("Arial", 14)
    )

    score_label.pack(pady=5)

    # Tamaño de cada bloque
    tamaño = 25

    # Posición inicial
    serpiente = [
        [250, 175],
        [225, 175],
        [200, 175]
    ]

    direccion = "Right"

    comida = [
        random.randrange(0, 500, tamaño),
        random.randrange(0, 350, tamaño)
    ]

    score = 0
    jugando = True

    def cambiar_direccion(event):

        nonlocal direccion

        if event.keysym == "Up" and direccion != "Down":
            direccion = "Up"

        elif event.keysym == "Down" and direccion != "Up":
            direccion = "Down"

        elif event.keysym == "Left" and direccion != "Right":
            direccion = "Left"

        elif event.keysym == "Right" and direccion != "Left":
            direccion = "Right"

    ventana.bind("<KeyPress>", cambiar_direccion)

    def mover():

        nonlocal comida, score, jugando

        if not jugando:
            return

        cabeza = serpiente[0].copy()

        if direccion == "Up":
            cabeza[1] -= tamaño

        elif direccion == "Down":
            cabeza[1] += tamaño

        elif direccion == "Left":
            cabeza[0] -= tamaño

        elif direccion == "Right":
            cabeza[0] += tamaño

        # Colisión con las paredes
        if (
            cabeza[0] < 0
            or cabeza[0] >= 500
            or cabeza[1] < 0
            or cabeza[1] >= 350
        ):

            perder()

            return

        # Colisión consigo misma
        if cabeza in serpiente:

            perder()

            return

        serpiente.insert(0, cabeza)

        # Comer
        if cabeza == comida:

            score += 1

            score_label.config(
                text=f"Puntos: {score}"
            )

            sumar_puntos(1)

            comida = [
                random.randrange(0, 500, tamaño),
                random.randrange(0, 350, tamaño)
            ]

        else:

            serpiente.pop()

        dibujar()

        ventana.after(100, mover)

    def dibujar():

        canvas.delete("all")

        # Comida
        canvas.create_rectangle(
            comida[0],
            comida[1],
            comida[0] + tamaño,
            comida[1] + tamaño,
            fill="red"
        )

        # Serpiente
        for parte in serpiente:

            canvas.create_rectangle(
                parte[0],
                parte[1],
                parte[0] + tamaño,
                parte[1] + tamaño,
                fill="lime"
            )

    def perder():

        nonlocal jugando

        jugando = False

        canvas.create_text(
            250,
            160,
            text="GAME OVER",
            fill="white",
            font=("Arial", 30, "bold")
        )

        canvas.create_text(
            250,
            200,
            text=f"Puntuación: {score}",
            fill="white",
            font=("Arial", 16)
        )

    dibujar()

    ventana.focus_force()

    mover()

    boton_menu().pack(pady=10)


# =========================================================
# TRES EN RAYA
# =========================================================

def tres_en_raya():

    limpiar_ventana()

    tk.Label(
        ventana,
        text="❌ Tres en Raya",
        bg=FONDO,
        fg=TEXTO,
        font=("Arial", 25, "bold")
    ).pack(pady=20)

    tablero = [
        ["", "", ""],
        ["", "", ""],
        ["", "", ""]
    ]

    turno = "X"

    botones = [
        [None, None, None],
        [None, None, None],
        [None, None, None]
    ]

    resultado = tk.Label(
        ventana,
        text="Turno: X",
        bg=FONDO,
        fg=TEXTO,
        font=("Arial", 15)
    )

    resultado.pack(pady=5)

    tablero_frame = tk.Frame(
        ventana,
        bg=FONDO
    )

    tablero_frame.pack()

    def ganador(jugador):

        # Filas
        for fila in tablero:

            if fila[0] == jugador and \
               fila[1] == jugador and \
               fila[2] == jugador:

                return True

        # Columnas
        for columna in range(3):

            if tablero[0][columna] == jugador and \
               tablero[1][columna] == jugador and \
               tablero[2][columna] == jugador:

                return True

        # Diagonal principal
        if tablero[0][0] == jugador and \
           tablero[1][1] == jugador and \
           tablero[2][2] == jugador:

            return True

        # Diagonal secundaria
        if tablero[0][2] == jugador and \
           tablero[1][1] == jugador and \
           tablero[2][0] == jugador:

            return True

        return False

    def empate():

        for fila in tablero:

            for casilla in fila:

                if casilla == "":
                    return False

        return True

    def desactivar():

        for fila in botones:

            for boton in fila:

                boton.config(state="disabled")

    def jugar(fila, columna):

        nonlocal turno

        global victorias, derrotas, empates, partidas

        if tablero[fila][columna] != "":
            return

        tablero[fila][columna] = turno

        botones[fila][columna].config(
            text=turno
        )

        if ganador(turno):

            resultado.config(
                text=f"🎉 ¡Gana {turno}!",
                fg=VERDE
            )

            sumar_puntos(5)

            partidas += 1
            victorias += 1

            desactivar()

            return

        if empate():

            resultado.config(
                text="🤝 ¡Empate!",
                fg=AMARILLO
            )

            sumar_puntos(1)

            partidas += 1
            empates += 1

            return

        if turno == "X":
            turno = "O"
        else:
            turno = "X"

        resultado.config(
            text=f"Turno: {turno}"
        )

    for fila in range(3):

        for columna in range(3):

            botones[fila][columna] = tk.Button(
                tablero_frame,
                text="",
                command=lambda f=fila, c=columna: jugar(f, c),
                width=5,
                height=2,
                font=("Arial", 25, "bold"),
                bg=BOTON,
                fg=TEXTO
            )

            botones[fila][columna].grid(
                row=fila,
                column=columna,
                padx=3,
                pady=3
            )

    boton_menu().pack(pady=20)


# =========================================================
# ESTADÍSTICAS
# =========================================================

def estadisticas():

    limpiar_ventana()

    tk.Label(
        ventana,
        text="🏆 Estadísticas",
        bg=FONDO,
        fg=TEXTO,
        font=("Arial", 28, "bold")
    ).pack(pady=30)

    texto = (
        f"⭐ Puntos actuales: {puntos}\n\n"
        f"🏆 Récord: {record}\n\n"
        f"🎮 Partidas: {partidas}\n\n"
        f"🥇 Victorias: {victorias}\n\n"
        f"💀 Derrotas: {derrotas}\n\n"
        f"🤝 Empates: {empates}"
    )

    tk.Label(
        ventana,
        text=texto,
        bg=FONDO,
        fg=TEXTO,
        font=("Arial", 16),
        justify="left"
    ).pack(pady=10)

    boton_menu().pack(pady=30)


# =========================================================
# INICIAR PROGRAMA
# =========================================================

menu_principal()

ventana.mainloop()
