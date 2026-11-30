import flet as ft
from datetime import datetime


def main(page: ft.Page):

    # =================================
    # CONFIGURACION GENERAL
    # =================================

    page.title = "Citas-CC"
    page.theme_mode = ft.ThemeMode.DARK
    page.bgcolor = "#050914"
    page.padding = 20

    NEGRO = "#050914"
    PANEL = "#0B1426"
    AZUL = "#008CFF"
    NEON = "#00D9FF"
    BLANCO = "#FFFFFF"
    VERDE = "#00D878"
    ROJO = "#FF3155"
    GRIS = "#A8B9D0"

    # =================================
    # BASE DE DATOS TEMPORAL
    # =================================

    citas = []
    siguiente_id = 1

    # =================================
    # FUNCIONES DE DISEÑO
    # =================================

    def titulo(texto, size=25):
        return ft.Text(
            texto,
            size=size,
            weight=ft.FontWeight.BOLD,
            color=BLANCO
        )

    def boton(texto, icono, accion, color=AZUL):
        return ft.Button(
            content=texto,
            icon=icono,
            bgcolor=color,
            color=BLANCO,
            style=ft.ButtonStyle(
                shape=ft.RoundedRectangleBorder(radius=12),
                padding=18
            ),
            on_click=accion
        )

    def tarjeta(contenido):
        return ft.Container(
            content=contenido,
            bgcolor=PANEL,
            padding=20,
            border_radius=18,
            border=ft.Border.all(1, AZUL)
        )

    # =================================
    # PAGINA PRINCIPAL
    # =================================

    def inicio(e=None):

        page.clean()

        bienvenida = ft.Column(
            controls=[
                ft.Icon(
                    ft.Icons.CALENDAR_MONTH,
                    size=100,
                    color=NEON
                ),

                ft.Text(
                    "BIENVENIDO",
                    size=38,
                    weight=ft.FontWeight.BOLD,
                    color=BLANCO
                ),

                ft.Text(
                    "Sistema de Reserva de Citas",
                    size=20,
                    color=NEON
                ),

                ft.Text(
                    "Agenda tus citas de forma rápida y sencilla",
                    size=14,
                    color=GRIS,
                    text_align=ft.TextAlign.CENTER
                ),

                ft.Container(height=20),

                ft.Button(
                    content="Ingresar a Reserva de Citas",
                    icon=ft.Icons.ARROW_FORWARD,
                    bgcolor=AZUL,
                    color=BLANCO,
                    style=ft.ButtonStyle(
                        shape=ft.RoundedRectangleBorder(radius=20),
                        padding=22
                    ),
                    on_click=reservas
                ),

                ft.Container(height=25),

                ft.Icon(
                    ft.Icons.FAVORITE,
                    size=35,
                    color=NEON
                ),

                ft.Text(
                    "Tu tiempo es nuestra prioridad.",
                    color=GRIS,
                    italic=True,
                    size=15
                )
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=18
        )

        page.add(
            ft.Container(
                content=bienvenida,
                bgcolor=NEGRO,
                border=ft.Border.all(2, AZUL),
                border_radius=25,
                padding=30,
                expand=True,
                alignment=ft.Alignment.CENTER
            )
        )

        page.update()

    # =================================
    # VALIDAR DATOS
    # =================================

    def validar(nombre, fecha, hora):

        if not nombre.strip():
            return "Escriba su Nombre."

        try:
            fecha_cita = datetime.strptime(
                fecha, "%d/%m/%Y"
            ).date()
        except ValueError:
            return "Fecha incorrecta. Usa DD/MM/AAAA."

        try:
            hora_cita = datetime.strptime(
                hora, "%H:%M"
            ).time()
        except ValueError:
            return "Hora incorrecta. Usa HH:MM."

        # Combinar fecha y hora para comparar
        nueva_cita = datetime.combine(
            fecha_cita, hora_cita
        )

        for cita in citas:

            fecha_existente = datetime.strptime(
                cita["fecha"], "%d/%m/%Y"
            ).date()

            hora_existente = datetime.strptime(
                cita["hora"], "%H:%M"
            ).time()

            cita_existente = datetime.combine(
                fecha_existente, hora_existente
            )

            diferencia_minutos = abs(
                (nueva_cita - cita_existente).total_seconds()
            ) / 60

            # No permitir otra cita en menos de 60 minutos
            if diferencia_minutos < 60:
                return (
                    "Debe haber al menos 1 hora entre cada cita. "
                    "Elige otro horario."
                )

        return None

    # =================================
    # PAGINA INDEPENDIENTE: HISTORIAL
    # =================================

    def historial(e=None):

        page.clean()

        lista_historial = ft.Column(
            spacing=12,
            scroll=ft.ScrollMode.AUTO
        )

        total = ft.Text(
            "",
            color=NEON,
            size=14,
            weight=ft.FontWeight.BOLD
        )

        # =================================
        # ACTUALIZAR HISTORIAL
        # =================================

        def actualizar_historial():

            lista_historial.controls.clear()

            total.value = f"{len(citas)} cita(s) registrada(s)"

            if not citas:

                lista_historial.controls.append(
                    ft.Container(
                        content=ft.Column(
                            controls=[
                                ft.Icon(
                                    ft.Icons.EVENT_BUSY,
                                    size=48,
                                    color=GRIS
                                ),

                                ft.Text(
                                    "Aún no hay citas en el historial.",
                                    color=GRIS,
                                    text_align=ft.TextAlign.CENTER
                                ),

                                ft.Text(
                                    "Las citas que registres aparecerán aquí.",
                                    color="#71839D",
                                    size=12,
                                    text_align=ft.TextAlign.CENTER
                                )
                            ],
                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            spacing=10
                        ),
                        padding=35,
                        alignment=ft.Alignment.CENTER,
                        bgcolor="#101D33",
                        border_radius=16
                    )
                )

            for cita in sorted(
                citas,
                key=lambda x: (
                    datetime.strptime(
                        x["fecha"], "%d/%m/%Y"
                    ),
                    x["hora"]
                )
            ):

                tarjeta_cita = ft.Container(
                    content=ft.Row(
                        controls=[
                            ft.Container(
                                content=ft.Icon(
                                    ft.Icons.EVENT_AVAILABLE,
                                    color=NEON,
                                    size=28
                                ),
                                bgcolor="#123354",
                                padding=14,
                                border_radius=14
                            ),

                            ft.Column(
                                controls=[
                                    ft.Text(
                                        cita["paciente"],
                                        size=17,
                                        weight=ft.FontWeight.BOLD,
                                        color=BLANCO
                                    ),

                                    ft.Row(
                                        controls=[
                                            ft.Icon(
                                                ft.Icons.CALENDAR_MONTH,
                                                color=GRIS,
                                                size=15
                                            ),

                                            ft.Text(
                                                cita["fecha"],
                                                color=GRIS,
                                                size=13
                                            )
                                        ],
                                        spacing=6
                                    ),

                                    ft.Row(
                                        controls=[
                                            ft.Icon(
                                                ft.Icons.ACCESS_TIME,
                                                color=NEON,
                                                size=15
                                            ),

                                            ft.Text(
                                                cita["hora"],
                                                color=NEON,
                                                size=13,
                                                weight=ft.FontWeight.BOLD
                                            )
                                        ],
                                        spacing=6
                                    )
                                ],
                                spacing=5,
                                expand=True
                            ),

                            ft.IconButton(
                                icon=ft.Icons.DELETE_OUTLINE,
                                icon_color=ROJO,
                                tooltip="Eliminar cita",
                                on_click=lambda e, cid=cita["id"]:
                                    eliminar_historial(cid)
                            )
                        ],
                        spacing=14,
                        vertical_alignment=ft.CrossAxisAlignment.CENTER
                    ),
                    bgcolor="#101D33",
                    padding=16,
                    border_radius=16,
                    border=ft.Border.all(1, "#203B5C")
                )

                lista_historial.controls.append(
                    tarjeta_cita
                )

            page.update()

        # =================================
        # ELIMINAR CITA DEL HISTORIAL
        # =================================

        def eliminar_historial(cid):

            citas[:] = [
                cita for cita in citas
                if cita["id"] != cid
            ]

            actualizar_historial()

        # =================================
        # ENCABEZADO DEL HISTORIAL
        # =================================

        encabezado_historial = ft.Row(
            controls=[
                ft.Container(
                    content=ft.Icon(
                        ft.Icons.HISTORY,
                        color=NEON,
                        size=32
                    ),
                    bgcolor="#123354",
                    padding=12,
                    border_radius=14
                ),

                ft.Column(
                    controls=[
                        titulo("HISTORIAL DE CITAS", 25),

                        ft.Text(
                            "Consulta y administra tus reservas",
                            color=GRIS,
                            size=13
                        )
                    ],
                    spacing=4,
                    expand=True
                )
            ],
            spacing=14
        )

        # =================================
        # MOSTRAR PAGINA DEL HISTORIAL
        # =================================

        page.add(
            ft.Column(
                controls=[
                    encabezado_historial,

                    ft.Divider(
                        color="#203B5C"
                    ),

                    ft.Container(
                        content=ft.Column(
                            controls=[
                                total,

                                ft.Divider(
                                    color="#203B5C"
                                ),

                                lista_historial
                            ],
                            spacing=14
                        ),
                        bgcolor=PANEL,
                        padding=22,
                        border_radius=20,
                        border=ft.Border.all(
                            1, "#174B80"
                        ),
                        expand=True
                    ),

                    ft.Row(
                        controls=[
                            boton(
                                "Volver a reservas",
                                ft.Icons.ARROW_BACK,
                                reservas,
                                "#14233B"
                            ),

                            boton(
                                "Inicio",
                                ft.Icons.HOME,
                                inicio,
                                "#14233B"
                            )
                        ],
                        wrap=True,
                        spacing=12
                    )
                ],
                spacing=20,
                expand=True,
                scroll=ft.ScrollMode.AUTO
            )
        )

        actualizar_historial()
        page.update()

    # =================================
    # PAGINA DE RESERVAS
    # =================================

    def reservas(e=None):

        page.clean()

        # =================================
        # CAMPO NOMBRE
        # =================================

        paciente = ft.TextField(
            label="Nombre",
            hint_text="Ejemplo: Ana Pérez",
            prefix_icon=ft.Icons.PERSON,
            bgcolor=PANEL,
            color=BLANCO,
            border_color=AZUL,
            focused_border_color=NEON,
            cursor_color=NEON,
            border_radius=12
        )

        # =================================
        # CAMPO FECHA
        # =================================

        fecha = ft.TextField(
            label="Fecha (DD/MM/AAAA)",
            hint_text="23/11/2026",
            prefix_icon=ft.Icons.CALENDAR_MONTH,
            bgcolor=PANEL,
            color=BLANCO,
            border_color=AZUL,
            focused_border_color=NEON,
            cursor_color=NEON,
            border_radius=12,
            expand=True
        )

        # =================================
        # FUNCION PARA RECIBIR FECHA
        # DEL CALENDARIO
        # =================================

        def seleccionar_fecha(e):

            if e.control.value:
                fecha.value = e.control.value.strftime(
                    "%d/%m/%Y"
                )

            page.update()

        # =================================
        # CREAR CALENDARIO
        # =================================

        calendario = ft.DatePicker(
            on_change=seleccionar_fecha,
            first_date=datetime(2020, 1, 1),
            last_date=datetime(2035, 12, 31)
        )

        # Agregar calendario a la página
        page.overlay.append(calendario)

        # =================================
        # ABRIR CALENDARIO
        # =================================

        def abrir_calendario(e):

            calendario.open = True
            page.update()

        # =================================
        # BOTON DEL CALENDARIO
        # =================================

        elegir_fecha = ft.IconButton(
            icon=ft.Icons.CALENDAR_MONTH,
            icon_color=NEON,
            tooltip="Elegir fecha",
            on_click=abrir_calendario
        )

        # Campo de fecha y botón juntos
        campo_fecha = ft.Row(
            controls=[
                fecha,
                elegir_fecha
            ],
            spacing=5
        )

        # =================================
        # CAMPO HORA
        # =================================

        hora = ft.TextField(
            label="Hora (HH:MM)",
            hint_text="10:30",
            prefix_icon=ft.Icons.ACCESS_TIME,
            bgcolor=PANEL,
            color=BLANCO,
            border_color=AZUL,
            focused_border_color=NEON,
            cursor_color=NEON,
            border_radius=12
        )

        mensaje = ft.Text(
            "",
            size=14
        )

        # =================================
        # GUARDAR CITA
        # =================================

        def guardar(e):

            nonlocal siguiente_id

            nombre = paciente.value or ""
            dia = fecha.value or ""
            tiempo = hora.value or ""

            error = validar(
                nombre,
                dia,
                tiempo
            )

            if error:

                mensaje.value = error
                mensaje.color = ROJO

                page.update()
                return

            citas.append({
                "id": siguiente_id,
                "paciente": nombre.strip(),
                "fecha": dia,
                "hora": tiempo
            })

            siguiente_id += 1

            paciente.value = ""
            fecha.value = ""
            hora.value = ""

            mensaje.value = "¡Cita guardada correctamente!"
            mensaje.color = VERDE

            page.update()

        # =================================
        # LIMPIAR FORMULARIO
        # =================================

        def limpiar(e):

            paciente.value = ""
            fecha.value = ""
            hora.value = ""

            mensaje.value = ""

            page.update()

        # =================================
        # FORMULARIO
        # =================================

        formulario = tarjeta(
            ft.Column(
                controls=[
                    titulo(
                        "✦ Nueva reserva",
                        22
                    ),

                    ft.Text(
                        "Ingresa tus datos",
                        color=GRIS,
                        size=13
                    ),

                    paciente,

                    campo_fecha,

                    hora,

                    mensaje,

                    ft.Row(
                        controls=[
                            ft.Button(
                                content="Guardar cita",
                                icon=ft.Icons.SAVE,
                                bgcolor=AZUL,
                                color=BLANCO,
                                on_click=guardar
                            ),

                            ft.Button(
                                content="Limpiar",
                                icon=ft.Icons.CLEAR,
                                bgcolor="#182A43",
                                color=BLANCO,
                                on_click=limpiar
                            )
                        ],
                        wrap=True,
                        spacing=10
                    )
                ],
                spacing=15
            )
        )

        # =================================
        # ENCABEZADO
        # =================================

        encabezado = ft.Row(
            controls=[
                ft.Icon(
                    ft.Icons.CALENDAR_MONTH,
                    color=NEON,
                    size=45
                ),

                ft.Column(
                    controls=[
                        titulo(
                            "RESERVA DE CITAS",
                            25
                        ),

                        ft.Text(
                            "Sistema de administración",
                            color=GRIS,
                            size=13
                        )
                    ],
                    spacing=3,
                    expand=True
                )
            ]
        )

        # =================================
        # BOTON VOLVER
        # =================================

        volver = ft.Button(
            content="Volver al inicio",
            icon=ft.Icons.ARROW_BACK,
            bgcolor="#14233B",
            color=NEON,
            on_click=inicio
        )

        # =================================
        # MOSTRAR PAGINA DE RESERVAS
        # =================================

        page.add(
            ft.Column(
                controls=[
                    encabezado,

                    ft.Divider(
                        color="#203B5C"
                    ),

                    ft.Container(
                        content=formulario,
                        width=760,
                        alignment=ft.Alignment.CENTER
                    ),

                    ft.Row(
                        controls=[
                            boton(
                                "Ver historial de citas",
                                ft.Icons.HISTORY,
                                historial,
                                "#123354"
                            ),

                            volver
                        ],
                        wrap=True,
                        spacing=12
                    )
                ],
                spacing=22,
                scroll=ft.ScrollMode.AUTO,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                expand=True
            )
        )

        page.update()

    # =================================
    # INICIAR APLICACION
    # =================================

    inicio()


ft.run(main)