import flet as ft

from database.connection import (
    obtener_historial,
    eliminar_historial
)

from views.layout import menu_lateral


def historial_view(page: ft.Page, navegar_a):

    id_seleccionado = {"id": None}

    # ==========================
    # CAMPOS DE DETALLE (solo lectura)
    # ==========================

    txt_id              = ft.TextField(label="ID",                   read_only=True, expand=True, dense=True)
    txt_id_ot           = ft.TextField(label="ID OT",                read_only=True, expand=True, dense=True)
    txt_id_equipo       = ft.TextField(label="ID Equipo",            read_only=True, expand=True, dense=True)
    txt_equipo          = ft.TextField(label="Equipo",               read_only=True, expand=True, dense=True)
    txt_tecnico         = ft.TextField(label="Técnico",              read_only=True, expand=True, dense=True)
    txt_fecha           = ft.TextField(label="Fecha realización",    read_only=True, expand=True, dense=True)
    txt_tipo            = ft.TextField(label="Tipo mantenimiento",   read_only=True, expand=True, dense=True)
    txt_estatus         = ft.TextField(label="Estatus",              read_only=True, expand=True, dense=True)
    txt_tiempo_est      = ft.TextField(label="Tiempo estimado (min)",read_only=True, expand=True, dense=True)
    txt_tiempo_real     = ft.TextField(label="Tiempo real (min)",    read_only=True, expand=True, dense=True)
    txt_costo_refac     = ft.TextField(label="Costo refacciones",    read_only=True, expand=True, dense=True)
    txt_costo_insumos   = ft.TextField(label="Costo insumos",        read_only=True, expand=True, dense=True)
    txt_costo_hora      = ft.TextField(label="Costo hora",           read_only=True, expand=True, dense=True)
    txt_costo_total     = ft.TextField(label="Costo total",          read_only=True, expand=True, dense=True)
    txt_descripcion     = ft.TextField(
        label="Descripción de acciones",
        read_only=True,
        multiline=True,
        min_lines=3,
        max_lines=5,
        expand=True
    )
    txt_refacciones     = ft.TextField(
        label="Refacciones usadas",
        read_only=True,
        multiline=True,
        min_lines=2,
        max_lines=3,
        expand=True
    )
    txt_insumos         = ft.TextField(
        label="Insumos usados",
        read_only=True,
        multiline=True,
        min_lines=2,
        max_lines=3,
        expand=True
    )
    txt_observaciones   = ft.TextField(
        label="Observaciones",
        read_only=True,
        multiline=True,
        min_lines=2,
        max_lines=3,
        expand=True
    )
    txt_fecha_registro  = ft.TextField(label="Fecha registro",       read_only=True, expand=True, dense=True)

    # ==========================
    # TABLA
    # ==========================

    tabla = ft.DataTable(
        expand=True,
        columns=[
            ft.DataColumn(ft.Text("Acción",          weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("ID",              weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("Equipo",          weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("Técnico",         weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("Fecha",           weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("Tipo",            weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("Estatus",         weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("T. Est. (min)",   weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("T. Real (min)",   weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("Costo Refac.",    weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("Costo Insumos",   weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("Costo Total",     weight=ft.FontWeight.BOLD)),
        ],
        rows=[]
    )

    # ==========================
    # LIMPIAR
    # ==========================

    def limpiar():
        id_seleccionado["id"]   = None
        txt_id.value            = ""
        txt_id_ot.value         = ""
        txt_id_equipo.value     = ""
        txt_equipo.value        = ""
        txt_tecnico.value       = ""
        txt_fecha.value         = ""
        txt_tipo.value          = ""
        txt_estatus.value       = ""
        txt_tiempo_est.value    = ""
        txt_tiempo_real.value   = ""
        txt_costo_refac.value   = ""
        txt_costo_insumos.value = ""
        txt_costo_hora.value    = ""
        txt_costo_total.value   = ""
        txt_descripcion.value   = ""
        txt_refacciones.value   = ""
        txt_insumos.value       = ""
        txt_observaciones.value = ""
        txt_fecha_registro.value = ""
        page.update()

    # ==========================
    # CARGAR TABLA
    # ==========================

    def cargar_datos():
        tabla.rows.clear()
        registros = obtener_historial()

        color_map = {
            "Finalizado":  "#C8E6C9",
            "Pendiente":   "#FFF9C4",
            "Incompleto":  "#FFCDD2",
        }

        for reg in registros:
            estatus    = str(reg.get("estatus", ""))
            color_fila = color_map.get(estatus, None)

            tabla.rows.append(
                ft.DataRow(
                    color=color_fila,
                    cells=[
                        ft.DataCell(
                            ft.ElevatedButton(
                                "Seleccionar",
                                icon=ft.Icons.EDIT,
                                on_click=lambda e, r=reg: seleccionar(r)
                            )
                        ),
                        ft.DataCell(ft.Text(str(reg.get("id_historial", "")))),
                        ft.DataCell(ft.Text(str(reg.get("nombre_equipo", "")))),
                        ft.DataCell(ft.Text(str(reg.get("nombre_tecnico", "") or "—"))),
                        ft.DataCell(ft.Text(str(reg.get("fecha_realizacion", "")))),
                        ft.DataCell(ft.Text(str(reg.get("tipo_mantenimiento", "")))),
                        ft.DataCell(ft.Text(str(reg.get("estatus", "")))),
                        ft.DataCell(ft.Text(str(reg.get("tiempo_estimado_min", "") or "—"))),
                        ft.DataCell(ft.Text(str(reg.get("tiempo_real_min", "") or "—"))),
                        ft.DataCell(ft.Text(str(reg.get("costo_refacciones", "0.00")))),
                        ft.DataCell(ft.Text(str(reg.get("costo_insumos", "0.00")))),
                        ft.DataCell(ft.Text(str(reg.get("costo_total", "0.00")))),
                    ]
                )
            )

        page.update()

    # ==========================
    # SELECCIONAR
    # ==========================

    def seleccionar(reg):
        id_seleccionado["id"]    = reg["id_historial"]
        txt_id.value             = str(reg.get("id_historial", ""))
        txt_id_ot.value          = str(reg.get("id_ot", "") or "—")
        txt_id_equipo.value      = str(reg.get("id_equipo", ""))
        txt_equipo.value         = str(reg.get("nombre_equipo", ""))
        txt_tecnico.value        = str(reg.get("nombre_tecnico", "") or "—")
        txt_fecha.value          = str(reg.get("fecha_realizacion", ""))
        txt_tipo.value           = str(reg.get("tipo_mantenimiento", ""))
        txt_estatus.value        = str(reg.get("estatus", ""))
        txt_tiempo_est.value     = str(reg.get("tiempo_estimado_min", "") or "")
        txt_tiempo_real.value    = str(reg.get("tiempo_real_min", "") or "")
        txt_costo_refac.value    = str(reg.get("costo_refacciones", "0.00"))
        txt_costo_insumos.value  = str(reg.get("costo_insumos", "0.00"))
        txt_costo_hora.value     = str(reg.get("costo_hora_aplicado", "") or "")
        txt_costo_total.value    = str(reg.get("costo_total", "0.00"))
        txt_descripcion.value    = str(reg.get("descripcion_acciones", ""))
        txt_refacciones.value    = str(reg.get("refacciones_usadas", "") or "")
        txt_insumos.value        = str(reg.get("insumos_usados", "") or "")
        txt_observaciones.value  = str(reg.get("observaciones", "") or "")
        txt_fecha_registro.value = str(reg.get("fecha_registro", ""))
        page.update()

    # ==========================
    # ELIMINAR
    # ==========================

    def eliminar(e):
        if id_seleccionado["id"] is None:
            page.snack_bar = ft.SnackBar(
                ft.Text("Seleccione un registro para eliminar")
            )
            page.snack_bar.open = True
            page.update()
            return

        if eliminar_historial(id_seleccionado["id"]):
            page.snack_bar = ft.SnackBar(ft.Text("Registro eliminado correctamente"))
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
                    "Historial de Mantenimiento",
                    size=26,
                    weight=ft.FontWeight.BOLD
                ),

                ft.Card(
                    content=ft.Container(
                        padding=20,
                        content=ft.Column(
                            controls=[

                                ft.Text(
                                    "Detalle del registro seleccionado",
                                    size=16,
                                    weight=ft.FontWeight.W_600,
                                    color="bluegrey700"
                                ),

                                ft.ResponsiveRow([
                                    ft.Container(col={"md": 1}, content=txt_id),
                                    ft.Container(col={"md": 1}, content=txt_id_ot),
                                    ft.Container(col={"md": 5}, content=txt_equipo),
                                    ft.Container(col={"md": 5}, content=txt_tecnico),
                                ]),

                                ft.ResponsiveRow([
                                    ft.Container(col={"md": 3}, content=txt_fecha),
                                    ft.Container(col={"md": 3}, content=txt_tipo),
                                    ft.Container(col={"md": 3}, content=txt_estatus),
                                    ft.Container(col={"md": 3}, content=txt_fecha_registro),
                                ]),

                                ft.ResponsiveRow([
                                    ft.Container(col={"md": 3}, content=txt_tiempo_est),
                                    ft.Container(col={"md": 3}, content=txt_tiempo_real),
                                    ft.Container(col={"md": 3}, content=txt_costo_hora),
                                    ft.Container(col={"md": 3}, content=txt_costo_total),
                                ]),

                                ft.ResponsiveRow([
                                    ft.Container(col={"md": 6}, content=txt_costo_refac),
                                    ft.Container(col={"md": 6}, content=txt_costo_insumos),
                                ]),

                                txt_descripcion,

                                ft.ResponsiveRow([
                                    ft.Container(col={"md": 6}, content=txt_refacciones),
                                    ft.Container(col={"md": 6}, content=txt_insumos),
                                ]),

                                txt_observaciones,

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
                    "Registros de Historial",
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
