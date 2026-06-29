import flet as ft

from database.connection import (
    obtener_ordenes_trabajo,
    obtener_orden_trabajo,
    eliminar_orden_trabajo
)

from views.layout import menu_lateral


def ordenes_trabajo_view(page: ft.Page, navegar_a):

    id_seleccionado = {"id": None}

    # ==========================
    # CAMPOS DE DETALLE (solo lectura)
    # ==========================

    txt_id_ot           = ft.TextField(label="ID OT",               read_only=True, expand=True, dense=True)
    txt_id_programacion = ft.TextField(label="ID Programación",      read_only=True, expand=True, dense=True)
    txt_tecnico         = ft.TextField(label="Técnico",              read_only=True, expand=True, dense=True)
    txt_puesto          = ft.TextField(label="Puesto",               read_only=True, expand=True, dense=True)
    txt_fecha_inicio    = ft.TextField(label="Fecha inicio",         read_only=True, expand=True, dense=True)
    txt_tiempo_inicio   = ft.TextField(label="Hora inicio",          read_only=True, expand=True, dense=True)
    txt_tiempo_final    = ft.TextField(label="Hora final",           read_only=True, expand=True, dense=True)
    txt_tiempo_real     = ft.TextField(label="Tiempo real",          read_only=True, expand=True, dense=True)
    txt_estado_inicial  = ft.TextField(label="Estado inicial equipo",read_only=True, expand=True, dense=True)
    txt_estado_final    = ft.TextField(label="Estado final equipo",  read_only=True, expand=True, dense=True)
    txt_epp             = ft.TextField(label="EPP requerido",        read_only=True, multiline=True, min_lines=2, max_lines=3, expand=True)
    txt_materiales      = ft.TextField(label="Materiales requeridos",read_only=True, multiline=True, min_lines=2, max_lines=3, expand=True)
    txt_descripcion     = ft.TextField(label="Descripción del trabajo", read_only=True, multiline=True, min_lines=3, max_lines=5, expand=True)
    txt_reparaciones    = ft.TextField(label="Reparaciones utilizadas", read_only=True, multiline=True, min_lines=2, max_lines=3, expand=True)
    txt_materiales_usados = ft.TextField(label="Materiales usados",  read_only=True, multiline=True, min_lines=2, max_lines=3, expand=True)
    txt_observaciones   = ft.TextField(label="Observaciones finales",read_only=True, multiline=True, min_lines=2, max_lines=3, expand=True)
    txt_firma           = ft.TextField(label="Firma técnico",        read_only=True, expand=True, dense=True)
    txt_evidencia       = ft.TextField(label="Ruta evidencia",       read_only=True, expand=True, dense=True)

    # ==========================
    # TABLA
    # ==========================

    tabla = ft.DataTable(
        expand=True,
        columns=[
            ft.DataColumn(ft.Text("Acción",          weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("ID OT",           weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("ID Program.",     weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("Técnico",         weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("Fecha inicio",    weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("Hora inicio",     weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("Hora final",      weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("Tiempo real",     weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("Estado inicial",  weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("Estado final",    weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("Firma técnico",   weight=ft.FontWeight.BOLD)),
        ],
        rows=[]
    )

    # ==========================
    # LIMPIAR
    # ==========================

    def limpiar():
        id_seleccionado["id"] = None
        txt_id_ot.value            = ""
        txt_id_programacion.value  = ""
        txt_tecnico.value          = ""
        txt_puesto.value           = ""
        txt_fecha_inicio.value     = ""
        txt_tiempo_inicio.value    = ""
        txt_tiempo_final.value     = ""
        txt_tiempo_real.value      = ""
        txt_estado_inicial.value   = ""
        txt_estado_final.value     = ""
        txt_epp.value              = ""
        txt_materiales.value       = ""
        txt_descripcion.value      = ""
        txt_reparaciones.value     = ""
        txt_materiales_usados.value = ""
        txt_observaciones.value    = ""
        txt_firma.value            = ""
        txt_evidencia.value        = ""
        page.update()

    # ==========================
    # CARGAR TABLA
    # ==========================

    def cargar_datos():
        tabla.rows.clear()
        ordenes = obtener_ordenes_trabajo()

        color_map = {
            "Funcionando":               "#C8E6C9",
            "Funcionando Parcial":       "#FFF9C4",
            "Fuera de Servicio":         "#FFCDD2",
            "Requiere Correctivo Extra": "#FFE0B2",
        }

        for ot in ordenes:
            estado = str(ot.get("estado_final", ""))
            color_fila = color_map.get(estado, None)

            tabla.rows.append(
                ft.DataRow(
                    color=color_fila,
                    cells=[
                        ft.DataCell(
                            ft.ElevatedButton(
                                "Seleccionar",
                                icon=ft.Icons.EDIT,
                                on_click=lambda e, o=ot: seleccionar(o)
                            )
                        ),
                        ft.DataCell(ft.Text(str(ot.get("id_ot", "")))),
                        ft.DataCell(ft.Text(str(ot.get("id_programacion", "")))),
                        ft.DataCell(ft.Text(str(ot.get("tecnico_ot", "")))),
                        ft.DataCell(ft.Text(str(ot.get("fecha_inicio", "")))),
                        ft.DataCell(ft.Text(str(ot.get("tiempo_inicio", "")))),
                        ft.DataCell(ft.Text(str(ot.get("tiempo_final", "") or "—"))),
                        ft.DataCell(ft.Text(str(ot.get("tiempo_real", "") or "—"))),
                        ft.DataCell(ft.Text(str(ot.get("estado_equipo_inicial", "")))),
                        ft.DataCell(ft.Text(str(ot.get("estado_final", "")))),
                        ft.DataCell(ft.Text(str(ot.get("nombre_firma_tecnico", "")))),
                    ]
                )
            )

        page.update()

    # ==========================
    # SELECCIONAR
    # ==========================

    def seleccionar(ot):
        id_seleccionado["id"]       = ot["id_ot"]
        txt_id_ot.value             = str(ot.get("id_ot", ""))
        txt_id_programacion.value   = str(ot.get("id_programacion", ""))
        txt_tecnico.value           = str(ot.get("tecnico_ot", ""))
        txt_puesto.value            = str(ot.get("puesto_tecnico", ""))
        txt_fecha_inicio.value      = str(ot.get("fecha_inicio", ""))
        txt_tiempo_inicio.value     = str(ot.get("tiempo_inicio", ""))
        txt_tiempo_final.value      = str(ot.get("tiempo_final", "") or "")
        txt_tiempo_real.value       = str(ot.get("tiempo_real", "") or "")
        txt_estado_inicial.value    = str(ot.get("estado_equipo_inicial", ""))
        txt_estado_final.value      = str(ot.get("estado_final", ""))
        txt_epp.value               = str(ot.get("requerimiento_seguridad_epp", "") or "")
        txt_materiales.value        = str(ot.get("requerimiento_materiales", "") or "")
        txt_descripcion.value       = str(ot.get("descripcion_trabajo", "") or "")
        txt_reparaciones.value      = str(ot.get("reparaciones_utilizadas", "") or "")
        txt_materiales_usados.value = str(ot.get("materiales_insumos_utilizados", "") or "")
        txt_observaciones.value     = str(ot.get("observaciones_finales", "") or "")
        txt_firma.value             = str(ot.get("nombre_firma_tecnico", ""))
        txt_evidencia.value         = str(ot.get("ruta_evidencia", "") or "")
        page.update()

    # ==========================
    # ELIMINAR
    # ==========================

    def eliminar(e):
        if id_seleccionado["id"] is None:
            page.snack_bar = ft.SnackBar(
                ft.Text("Seleccione una OT para eliminar")
            )
            page.snack_bar.open = True
            page.update()
            return

        if eliminar_orden_trabajo(id_seleccionado["id"]):
            page.snack_bar = ft.SnackBar(ft.Text("OT eliminada correctamente"))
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
                    "Órdenes de Trabajo",
                    size=26,
                    weight=ft.FontWeight.BOLD
                ),

                ft.Card(
                    content=ft.Container(
                        padding=20,
                        content=ft.Column(
                            controls=[

                                ft.Text(
                                    "Detalle de la OT seleccionada",
                                    size=16,
                                    weight=ft.FontWeight.W_600,
                                    color="bluegrey700"
                                ),

                                ft.ResponsiveRow([
                                    ft.Container(col={"md": 2}, content=txt_id_ot),
                                    ft.Container(col={"md": 2}, content=txt_id_programacion),
                                    ft.Container(col={"md": 4}, content=txt_tecnico),
                                    ft.Container(col={"md": 4}, content=txt_puesto),
                                ]),

                                ft.ResponsiveRow([
                                    ft.Container(col={"md": 3}, content=txt_fecha_inicio),
                                    ft.Container(col={"md": 3}, content=txt_tiempo_inicio),
                                    ft.Container(col={"md": 3}, content=txt_tiempo_final),
                                    ft.Container(col={"md": 3}, content=txt_tiempo_real),
                                ]),

                                ft.ResponsiveRow([
                                    ft.Container(col={"md": 6}, content=txt_estado_inicial),
                                    ft.Container(col={"md": 6}, content=txt_estado_final),
                                ]),

                                ft.ResponsiveRow([
                                    ft.Container(col={"md": 6}, content=txt_epp),
                                    ft.Container(col={"md": 6}, content=txt_materiales),
                                ]),

                                txt_descripcion,

                                ft.ResponsiveRow([
                                    ft.Container(col={"md": 6}, content=txt_reparaciones),
                                    ft.Container(col={"md": 6}, content=txt_materiales_usados),
                                ]),

                                txt_observaciones,

                                ft.ResponsiveRow([
                                    ft.Container(col={"md": 6}, content=txt_firma),
                                    ft.Container(col={"md": 6}, content=txt_evidencia),
                                ]),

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
                    "Lista de Órdenes de Trabajo",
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


