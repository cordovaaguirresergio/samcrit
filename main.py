# main.py

import flet as ft
import warnings

warnings.filterwarnings(
    "ignore",
    category=DeprecationWarning
)

from views.login import login_view
from views.dashboard_principal import dashboard_principal
from views.equipos import equipos_view
from views.fichas_tecnicas import fichas_tecnicas_view
from views.usuarios import usuarios_view
from views.procedimientos import procedimientos_view
from views.calendario_mantenimiento import calendario_mantenimiento_view
from views.programacion import programacion_view
from views.ordenes_trabajo import ordenes_trabajo_view
from views.solicitudes import solicitudes_view
from views.historial import historial_view


def main(page: ft.Page):

    page.title = "SAMCRIT - Sonora"

    page.window_width = 1600
    page.window_height = 900
    page.window_resizable = False

    page.bgcolor = "#F7F7FA"
    page.theme_mode = ft.ThemeMode.LIGHT

    def sesion_iniciada():
        return hasattr(page, "usuario_id")

    def mostrar_login():
        page.controls.clear()
        page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
        page.vertical_alignment = ft.MainAxisAlignment.CENTER
        page.add(login_view(page, navegar_a))

    def navegar_a(ruta):

        if ruta != "/" and not sesion_iniciada():
            mostrar_login()
            page.update()
            return

        page.controls.clear()

        page.horizontal_alignment = ft.CrossAxisAlignment.START
        page.vertical_alignment = ft.MainAxisAlignment.START

        # LOGIN
        if ruta == "/":
            mostrar_login()

        # DASHBOARD
        elif ruta == "/dashboard":
            page.add(dashboard_principal(page, navegar_a))

        # FICHAS TÉCNICAS
        elif ruta == "/fichas_tecnicas":
            page.add(fichas_tecnicas_view(page, navegar_a))

        # EQUIPOS
        elif ruta == "/equipos":
            page.add(equipos_view(page, navegar_a))

        # CAL. DE MANTENIMIENTO
        elif ruta == "/calendario_mantenimiento":
            page.add(calendario_mantenimiento_view(page, navegar_a))

        # SOLICITUDES
        elif ruta == "/solicitudes":
            page.add(solicitudes_view(page, navegar_a))

        # PROCEDIMIENTOS
        elif ruta == "/procedimientos":
            page.add(procedimientos_view(page, navegar_a))

        # OT'S
        elif ruta == "/ordenes_trabajos":
            page.add(ordenes_trabajo_view(page, navegar_a))

        # PROGRAMACIÓN
        elif ruta == "/programacion":
            page.add(programacion_view(page, navegar_a))

        # HISTORIAL DE MANTENIMIENTO
        elif ruta == "/historial":
            page.add(historial_view(page, navegar_a))

        # USUARIOS
        elif ruta == "/usuarios":
            page.add(usuarios_view(page, navegar_a))

        else:
            page.add(ft.Text("Página no encontrada"))

        page.update()

    navegar_a("/")


if __name__ == "__main__":
    ft.app(
        target=main,
        assets_dir="assets"
    )