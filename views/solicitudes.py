import flet as ft

from database.connection import (
    obtener_solicitudes,
    eliminar_solicitud
)

from views.layout import menu_lateral


def solicitudes_view(page: ft.Page, navegar_a):

    id_seleccionado = {"id": None}

    # ==========================
    # CAMPOS DE DETALLE (solo lectura)
    # ==========================

    txt_id          = ft.TextField(label="ID",              read_only=True, expand=True, dense=True)
    txt_razon       = ft.TextField(label="Razón",           read_only=True, expand=True, dense=True)
    txt_categoria   = ft.TextField(label="Categoría",       read_only=True, expand=True, dense=True)
    txt_prioridad   = ft.TextField(label="Prioridad",       read_only=True, expand=True, dense=True)
    txt_funciona    = ft.TextField(label="¿Equipo funciona?",read_only=True, expand=True, dense=True)
    txt_fecha       = ft.TextField(label="Fecha",           read_only=True, expand=True, dense=True)
    txt_nombre      = ft.TextField(label="Solicitante",     read_only=True, expand=True, dense=True)
    txt_puesto      = ft.TextField(label="Puesto",          read_only=True, expand=True, dense=True)
    txt_area        = ft.TextField(label="Área",            read_only=True, expand=True, dense=True)
    txt_ubicacion   = ft.TextField(label="Ubicación",       read_only=True, expand=True, dense=True)
    txt_equipo      = ft.TextField(label="Equipo reportado",read_only=True, expand=True, dense=True)
    txt_descripcion = ft.TextField(
        label="Descripción del problema",
        read_only=True,
        multiline=True,
        min_lines=3,
        max_lines=5,
        expand=True
    )

    # ==========================
    # TABLA
    # ==========================

    tabla = ft.DataTable(
        expand=True,
        columns=[
            ft.DataColumn(ft.Text("Acción",    weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("ID",        weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("Fecha",     weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("Prioridad", weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("Categoría", weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("Solicitante",weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("Área",      weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("Equipo",    weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("Funciona",  weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("Descripción",weight=ft.FontWeight.BOLD)),
        ],
        rows=[]
    )

    # ==========================
    # LIMPIAR
    # ==========================

    def limpiar():
        id_seleccionado["id"] = None
        txt_id.value          = ""
        txt_razon.value       = ""
        txt_categoria.value   = ""
        txt_prioridad.value   = ""
        txt_funciona.value    = ""
        txt_fecha.value       = ""
        txt_nombre.value      = ""
        txt_puesto.value      = ""
        txt_area.value        = ""
        txt_ubicacion.value   = ""
        txt_equipo.value      = ""
        txt_descripcion.value = ""
        page.update()

    # ==========================
    # CARGAR TABLA
    # ==========================

    def cargar_datos():
        tabla.rows.clear()
        solicitudes = obtener_solicitudes()

        color_map = {
            "Urgente":   "#FFCDD2",
            "Programar": "#FFF9C4",
        }

        for sol in solicitudes:
            prioridad  = str(sol.get("prioridad", ""))
            color_fila = color_map.get(prioridad, None)

            tabla.rows.append(
                ft.DataRow(
                    color=color_fila,
                    cells=[
                        ft.DataCell(
                            ft.ElevatedButton(
                                "Seleccionar",
                                icon=ft.Icons.EDIT,
                                on_click=lambda e, s=sol: seleccionar(s)
                            )
                        ),
                        ft.DataCell(ft.Text(str(sol.get("id_sol", "")))),
                        ft.DataCell(ft.Text(str(sol.get("fecha", "")))),
                        ft.DataCell(ft.Text(str(sol.get("prioridad", "")))),
                        ft.DataCell(ft.Text(str(sol.get("categoria", "")))),
                        ft.DataCell(ft.Text(str(sol.get("nombre", "")))),
                        ft.DataCell(ft.Text(str(sol.get("area", "")))),
                        ft.DataCell(ft.Text(str(sol.get("nombre_equipo", "")))),
                        ft.DataCell(ft.Text(str(sol.get("equipo_funciona", "")))),
                        ft.DataCell(ft.Text(
                            str(sol.get("descripcion_fsa", ""))[:60] + "..."
                            if len(str(sol.get("descripcion_fsa", ""))) > 60
                            else str(sol.get("descripcion_fsa", ""))
                        )),
                    ]
                )
            )

        page.update()

    # ==========================
    # SELECCIONAR
    # ==========================

    def seleccionar(sol):
        id_seleccionado["id"] = sol["id_sol"]
        txt_id.value          = str(sol.get("id_sol", ""))
        txt_razon.value       = str(sol.get("razon", ""))
        txt_categoria.value   = str(sol.get("categoria", ""))
        txt_prioridad.value   = str(sol.get("prioridad", ""))
        txt_funciona.value    = str(sol.get("equipo_funciona", ""))
        txt_fecha.value       = str(sol.get("fecha", ""))
        txt_nombre.value      = str(sol.get("nombre", ""))
        txt_puesto.value      = str(sol.get("puesto", ""))
        txt_area.value        = str(sol.get("area", ""))
        txt_ubicacion.value   = str(sol.get("ubicacion", ""))
        txt_equipo.value      = str(sol.get("nombre_equipo", ""))
        txt_descripcion.value = str(sol.get("descripcion_fsa", ""))
        page.update()

    # ==========================
    # ELIMINAR
    # ==========================

    def eliminar(e):
        if id_seleccionado["id"] is None:
            page.snack_bar = ft.SnackBar(
                ft.Text("Seleccione una solicitud para eliminar")
            )
            page.snack_bar.open = True
            page.update()
            return

        if eliminar_solicitud(id_seleccionado["id"]):
            page.snack_bar = ft.SnackBar(ft.Text("Solicitud eliminada correctamente"))
            page.snack_bar.open = True
            limpiar()
            cargar_datos()

        page.update()

    cargar_datos()

    # ==========================
    # VISTA
    # ==========================

    contenido = ft.Container(
        expand=True,
        padding=20,
        content=ft.Column(
            expand=True,
            controls=[

                ft.Text(
                    "Solicitudes de Mantenimiento",
                    size=26,
                    weight=ft.FontWeight.BOLD
                ),

                ft.Card(
                    content=ft.Container(
                        padding=20,
                        content=ft.Column(
                            controls=[

                                ft.Text(
                                    "Detalle de la solicitud seleccionada",
                                    size=16,
                                    weight=ft.FontWeight.W_600,
                                    color="bluegrey700"
                                ),

                                ft.ResponsiveRow([
                                    ft.Container(col={"md": 1}, content=txt_id),
                                    ft.Container(col={"md": 3}, content=txt_fecha),
                                    ft.Container(col={"md": 2}, content=txt_prioridad),
                                    ft.Container(col={"md": 3}, content=txt_categoria),
                                    ft.Container(col={"md": 3}, content=txt_razon),
                                ]),

                                ft.ResponsiveRow([
                                    ft.Container(col={"md": 4}, content=txt_nombre),
                                    ft.Container(col={"md": 4}, content=txt_puesto),
                                    ft.Container(col={"md": 4}, content=txt_area),
                                ]),

                                ft.ResponsiveRow([
                                    ft.Container(col={"md": 4}, content=txt_ubicacion),
                                    ft.Container(col={"md": 5}, content=txt_equipo),
                                    ft.Container(col={"md": 3}, content=txt_funciona),
                                ]),

                                txt_descripcion,

                                ft.Row(
                                    controls=[
                                        ft.ElevatedButton(
                                            "Eliminar",
                                            on_click=eliminar
                                        ),
                                        ft.OutlinedButton(
                                            "Limpiar",
                                            on_click=lambda e: limpiar()
                                        )
                                    ]
                                )
                            ]
                        )
                    )
                ),

                ft.Text(
                    "Lista de Solicitudes",
                    size=16,
                    weight=ft.FontWeight.W_600,
                    color="bluegrey700"
                ),

                ft.Container(
                    expand=True,
                    border=ft.Border.all(1, "black12"),
                    border_radius=6,
                    bgcolor="white",
                    padding=10,
                    content=ft.Column(
                        expand=True,
                        scroll=ft.ScrollMode.AUTO,
                        controls=[
                            ft.Row(
                                [tabla],
                                scroll=ft.ScrollMode.AUTO,
                                vertical_alignment=ft.CrossAxisAlignment.START
                            )
                        ]
                    )
                )
            ]
        )
    )

    return ft.Row(
        expand=True,
        controls=[
            menu_lateral(page, navegar_a),
            contenido
        ]
    )