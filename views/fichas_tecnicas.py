# views/fichas_tecnicas.py

import flet as ft
from views.layout import menu_lateral
from database.connection import (
    obtener_equipos_dropdown,
    obtener_ficha_por_equipo
)


def fichas_tecnicas_view(page, navegar_a):

    # ==========================
    # CARGAR EQUIPOS
    # ==========================

    equipos = obtener_equipos_dropdown()

    # ==========================
    # CONTROLES
    # ==========================

    txt_funcion = ft.TextField(
        label="Función del equipo",
        multiline=True,
        min_lines=3,
        max_lines=5
    )

    txt_caracteristicas = ft.TextField(
        label="Características",
        multiline=True,
        min_lines=3,
        max_lines=5
    )

    txt_peso = ft.TextField(label="Peso")
    txt_altura = ft.TextField(label="Altura")
    txt_ancho = ft.TextField(label="Ancho")
    txt_largo = ft.TextField(label="Largo")

    txt_refacciones = ft.TextField(
        label="Refacciones críticas",
        multiline=True,
        min_lines=2
    )

    txt_insumos = ft.TextField(
        label="Insumos",
        multiline=True,
        min_lines=2
    )

    combo_proveedor = ft.Dropdown(
        label="Tipo proveedor",
        options=[
            ft.dropdown.Option("Interno"),
            ft.dropdown.Option("Externo"),
            ft.dropdown.Option("Ambos")
        ]
    )

    txt_nombre_proveedor = ft.TextField(
        label="Proveedor mantenimiento"
    )

    txt_proveedor_refacciones = ft.TextField(
        label="Proveedor refacciones"
    )

    txt_proveedor_insumos = ft.TextField(
        label="Proveedor insumos"
    )

    txt_estado = ft.TextField(
        label="Estado observado",
        multiline=True,
        min_lines=2
    )

    txt_elaboro = ft.TextField(
        label="Elaboró"
    )

    txt_fecha_elaboracion = ft.TextField(
        label="Fecha elaboración (YYYY-MM-DD)"
    )

    txt_fecha_revision = ft.TextField(
        label="Fecha revisión (YYYY-MM-DD)"
    )

    # ==========================
    # EVENTO DROPDOWN
    # ==========================

    def cargar_ficha(e):

        id_equipo = combo_equipo.value

        print("Equipo seleccionado:", id_equipo)

        ficha = obtener_ficha_por_equipo(id_equipo)

        print("Ficha encontrada:", ficha)

        if not ficha:
            return

        txt_funcion.value = ficha.get("funcion", "")
        txt_caracteristicas.value = ficha.get("caracteristicas", "")

        txt_peso.value = str(ficha.get("peso", "") or "")
        txt_altura.value = str(ficha.get("altura", "") or "")
        txt_ancho.value = str(ficha.get("ancho", "") or "")
        txt_largo.value = str(ficha.get("largo", "") or "")

        txt_refacciones.value = ficha.get(
            "refacciones_criticas", ""
        )

        txt_insumos.value = ficha.get(
            "insumos", ""
        )

        combo_proveedor.value = ficha.get(
            "proveedor_mant_tipo", ""
        )

        txt_nombre_proveedor.value = ficha.get(
            "proveedor_mant_nombre", ""
        )

        txt_proveedor_refacciones.value = ficha.get(
            "proveedores_refacciones", ""
        )

        txt_proveedor_insumos.value = ficha.get(
            "proveedores_insumos", ""
        )

        txt_estado.value = ficha.get(
            "estado_observaciones", ""
        )

        txt_elaboro.value = ficha.get(
            "elaboro", ""
        )

        if ficha.get("fecha_elaboracion"):
            txt_fecha_elaboracion.value = str(
                ficha["fecha_elaboracion"]
            )

        if ficha.get("fecha_revision"):
            txt_fecha_revision.value = str(
                ficha["fecha_revision"]
            )

        page.update()

    # ==========================
    # DROPDOWN EQUIPOS
    # ==========================

    combo_equipo = ft.Dropdown(
    label="Equipo",
    width=700,
    on_select=cargar_ficha,
    options=[
        ft.dropdown.Option(
            key=str(e["id_equipo"]),
            text=f'{e["codigo_inventario"]} - {e["nombre_equipo"]}'
        )
        for e in equipos
    ]
)

    # ==========================
    # GUARDAR
    # ==========================

    def guardar(e):
        print("Guardar ficha técnica")

    # ==========================
    # VISTA
    # ==========================

    return ft.Row(
        [
            menu_lateral(page, navegar_a),

            ft.VerticalDivider(width=1),

            ft.Container(
                expand=True,
                padding=20,
                content=ft.Column(
                    [
                        ft.Text(
                            "Fichas Técnicas",
                            size=30,
                            weight=ft.FontWeight.BOLD
                        ),

                        combo_equipo,

                        txt_funcion,
                        txt_caracteristicas,

                        ft.Row(
                            [
                                txt_peso,
                                txt_altura,
                                txt_ancho,
                                txt_largo
                            ]
                        ),

                        txt_refacciones,
                        txt_insumos,

                        combo_proveedor,

                        txt_nombre_proveedor,
                        txt_proveedor_refacciones,
                        txt_proveedor_insumos,

                        txt_estado,

                        txt_elaboro,
                        txt_fecha_elaboracion,
                        txt_fecha_revision,

                        ft.ElevatedButton(
                            content=ft.Text("Guardar"),
                            on_click=guardar
                        )
                    ],
                    scroll=ft.ScrollMode.AUTO
                )
            )
        ],
        expand=True
    )