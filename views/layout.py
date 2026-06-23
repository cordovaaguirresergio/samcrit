# views/layout.py

import flet as ft

CRIT_MORADO = "#6A1B9A"


def item_menu(icono, texto, ruta, navegar):

    def click(e):
        navegar(ruta)

    return ft.Container(
        bgcolor=CRIT_MORADO,
        border_radius=12,
        padding=10,
        margin=ft.margin.only(bottom=8),
        on_click=click,
        content=ft.Row(
            [
                ft.Icon(
                    icono,
                    color="white",
                    size=20
                ),
                ft.Text(
                    texto,
                    color="white",
                    size=15
                )
            ]
        )
    )


def menu_lateral(page, navegar):

    return ft.Container(
        width=270,
        bgcolor="white",
        padding=20,
        content=ft.Column(
            [

                # ===== Encabezado =====

                ft.Row(
                    [
                        ft.Image(
                            src="logo.png",
                            width=220
                        )
                    ],
                    alignment=ft.MainAxisAlignment.CENTER
                ),

                ft.Container(height=10),

                ft.Divider(),

                ft.Container(height=10),

                # ===== Menú =====

ft.Container(
    bgcolor="#6A1B9A",
    border_radius=12,
    padding=10,
    on_click=lambda e: navegar("/dashboard"),
    content=ft.Row(
        [
            ft.Text(
                "Dashboard",
                color="white"
            )
        ],
    )
),

ft.Container(
    bgcolor="#6A1B9A",
    border_radius=12,
    padding=10,
    on_click=lambda e: navegar("/fichas_tecnicas"),
    content=ft.Row(
        [
            ft.Text(
                "Fichas técnicas",
                color="white"
            )
        ],
    )
),

ft.Container(
    bgcolor="#6A1B9A",
    border_radius=12,
    padding=10,
    on_click=lambda e: navegar("/equipos"),
    content=ft.Row(
        [
            ft.Text(
                "Equipos",
                color="white"
            )
        ],
    )
),

ft.Container(
    bgcolor="#6A1B9A",
    border_radius=12,
    padding=10,
    on_click=lambda e: navegar("/calendario_mantenimiento"),
    content=ft.Row(
        [
            ft.Text(
                "Cal. de mantenimiento",
                color="white"
            )
        ],
    )
),

ft.Container(
    bgcolor="#6A1B9A",
    border_radius=12,
    padding=10,
    on_click=lambda e: navegar("/solicitudes"),
    content=ft.Row(
        [
            ft.Text(
                "Solicitudes",
                color="white"
            )
        ],
    )
),

ft.Container(
    bgcolor="#6A1B9A",
    border_radius=12,
    padding=10,
    on_click=lambda e: navegar("/procedimientos"),
    content=ft.Row(
        [
            ft.Text(
                "Procedimiento",
                color="white"
            )
        ],
    )
),

ft.Container(
    bgcolor="#6A1B9A",
    border_radius=12,
    padding=10,
    on_click=lambda e: navegar("/ordenes_trabajos"),
    content=ft.Row(
        [
            ft.Text(
                "OT's",
                color="white"
            )
        ],
    )
),

ft.Container(
    bgcolor="#6A1B9A",
    border_radius=12,
    padding=10,
    on_click=lambda e: navegar("/programacion"),
    content=ft.Row(
        [
            ft.Text(
                "Programación",
                color="white"
            )
        ],
    )
),

ft.Container(
    bgcolor="#6A1B9A",
    border_radius=12,
    padding=10,
    on_click=lambda e: navegar("/historial"),
    content=ft.Row(
        [
            ft.Text(
                "Historial de mantenimiento",
                color="white"
            )
        ],
    )
),

ft.Container(
    bgcolor="#6A1B9A",
    border_radius=12,
    padding=10,
    on_click=lambda e: navegar("/usuarios"),
    content=ft.Row(
        [
            ft.Text(
                "Usuarios",
                color="white"
            )
        ],
    )
),
            ],
            scroll=ft.ScrollMode.AUTO
        )
    )