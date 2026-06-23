# views/dashboard_principal.py

import flet as ft
from views.layout import menu_lateral


def tarjeta(titulo, valor, color):

    return ft.Container(
        bgcolor="white",
        border_radius=18,
        padding=20,
        expand=True,
        content=ft.Column(
            [
                ft.Text(
                    titulo,
                    color="#666",
                    size=14
                ),
                ft.Text(
                    str(valor),
                    size=32,
                    weight=ft.FontWeight.BOLD,
                    color=color
                )
            ],
            spacing=5
        )
    )


def dashboard_principal(page, navegar):

    contenido = ft.Container(
        expand=True,
        bgcolor="#F7F7FA",
        padding=30,
        content=ft.Column(
            [
                ft.Text(
                    f"¡Bienvenido, {getattr(page,'usuario_nombre','Usuario')}!",
                    size=36,
                    weight=ft.FontWeight.BOLD
                ),

                ft.Text(
                    "Aquí tienes un resumen del estado del sistema.",
                    color="#666"
                ),

                ft.Container(height=20),

                ft.Row(
                    [
                        tarjeta(
                            "Equipos Activos",
                            128,
                            "#F59E0B"
                        ),

                        tarjeta(
                            "Solicitudes Abiertas",
                            15,
                            "#EC4899"
                        ),

                        tarjeta(
                            "OT's en Proceso",
                            8,
                            "#7C3AED"
                        ),

                        tarjeta(
                            "Mantenimientos",
                            42,
                            "#22C55E"
                        ),
                    ]
                ),

                ft.Container(height=25),

                ft.Container(
                    bgcolor="white",
                    border_radius=20,
                    padding=20,
                    height=250,
                    content=ft.Column(
                        [
                            ft.Text(
                                "Resumen de Mantenimientos",
                                size=20,
                                weight=ft.FontWeight.BOLD
                            ),

                            ft.Text(
                                "Aquí posteriormente colocarás tu gráfica."
                            )
                        ]
                    )
                ),

                ft.Container(height=20),

                ft.Row(
                    [
                        ft.Container(
                            expand=True,
                            height=250,
                            bgcolor="white",
                            border_radius=20,
                            padding=20,
                            content=ft.Text(
                                "Equipos por Estado"
                            )
                        ),

                        ft.Container(
                            expand=True,
                            height=250,
                            bgcolor="white",
                            border_radius=20,
                            padding=20,
                            content=ft.Text(
                                "OT's Recientes"
                            )
                        )
                    ]
                )
            ],
            scroll=ft.ScrollMode.AUTO
        )
    )

    return ft.Row(
        [
            menu_lateral(
                page,
                navegar
            ),
            contenido
        ],
        expand=True
    )