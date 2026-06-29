import flet as ft

from database.connection import (
    obtener_planes_pendientes,
    obtener_usuarios_tecnicos,
    asignar_tecnico_plan,
    obtener_planes_con_equipo
)

from views.layout import menu_lateral


def programacion_view(page: ft.Page, navegar_a):

    id_seleccionado = {"id": None}

    # ==========================
    # DATOS DE REFERENCIA
    # ==========================

    tecnicos    = obtener_usuarios_tecnicos()
    planes_data = {"lista": []}

    combo_tecnico = ft.Dropdown(
        label="Asignar técnico",
        expand=True,
        options=[
            ft.dropdown.Option(
                key=str(t["id_tecnico"]),
                text=t["nombre_completo"]
            )
            for t in tecnicos
        ]
    )

    txt_fecha_ejecucion = ft.TextField(
        label="Fecha de ejecución",
        expand=True,
        dense=True,
        hint_text="AAAA-MM-DD"
    )

    dd_estado = ft.Dropdown(
        label="Estado",
        expand=True,
        options=[
            ft.dropdown.Option("Pendiente"),
            ft.dropdown.Option("Asignado"),
            ft.dropdown.Option("Finalizado"),
            ft.dropdown.Option("Cancelado")
        ]
    )

    # ==========================
    # PANEL DE DETALLE (solo lectura)
    # ==========================

    txt_detalle_equipo     = ft.TextField(label="Equipo",            read_only=True, expand=True, dense=True)
    txt_detalle_actividad  = ft.TextField(label="Actividad",         read_only=True, expand=True, dense=True)
    txt_detalle_tipo       = ft.TextField(label="Tipo",              read_only=True, expand=True, dense=True)
    txt_detalle_tipo_mp    = ft.TextField(label="Tipo MP",           read_only=True, expand=True, dense=True)
    txt_detalle_prioridad  = ft.TextField(label="Prioridad",         read_only=True, expand=True, dense=True)
    txt_detalle_frecuencia = ft.TextField(label="Frecuencia (días)", read_only=True, expand=True, dense=True)
    txt_detalle_fecha      = ft.TextField(label="Fecha sugerida",    read_only=True, expand=True, dense=True)
    txt_detalle_tiempo     = ft.TextField(label="Tiempo est. (min)", read_only=True, expand=True, dense=True)
    txt_detalle_insumos    = ft.TextField(label="Insumos",           read_only=True, multiline=True, min_lines=2, max_lines=3, expand=True)
    txt_detalle_epp        = ft.TextField(label="EPP",               read_only=True, multiline=True, min_lines=2, max_lines=3, expand=True)

    # ==========================
    # TABLA
    # ==========================

    tabla = ft.DataTable(
        expand=True,
        columns=[
            ft.DataColumn(ft.Text("Acción",         weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("ID",             weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("Equipo",         weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("Actividad",      weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("Tipo",           weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("Tipo MP",        weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("Prioridad",      weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("Fecha sugerida", weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("Tiempo (min)",   weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("Estado",         weight=ft.FontWeight.BOLD)),
        ],
        rows=[]
    )

    # ==========================
    # LIMPIAR
    # ==========================

    def limpiar():
        id_seleccionado["id"] = None
        combo_tecnico.value = None
        txt_fecha_ejecucion.value = ""
        dd_estado.value = None
        txt_detalle_equipo.value = ""
        txt_detalle_actividad.value = ""
        txt_detalle_tipo.value = ""
        txt_detalle_tipo_mp.value = ""
        txt_detalle_prioridad.value = ""
        txt_detalle_frecuencia.value = ""
        txt_detalle_fecha.value = ""
        txt_detalle_tiempo.value = ""
        txt_detalle_insumos.value = ""
        txt_detalle_epp.value = ""
        page.update()

    # ==========================
    # CARGAR TABLA
    # ==========================

    def cargar_datos():
        tabla.rows.clear()
        planes = obtener_planes_con_equipo()
        planes_data["lista"] = planes

        color_map = {
            "Urgente":   "#FFCDD2",
            "Alta":      "#FFE0B2",
            "Media":     "#FFF9C4",
            "Baja":      "#C8E6C9",
            "Finalizado":"#E0E0E0",
            "Cancelado": "#F5F5F5"
        }

        for plan in planes:
            prioridad = str(plan.get("prioridad", ""))
            estado    = str(plan.get("estado_plan", ""))
            color_fila = color_map.get(estado) or color_map.get(prioridad) or None

            tabla.rows.append(
                ft.DataRow(
                    color=color_fila,
                    cells=[
                        ft.DataCell(
                            ft.ElevatedButton(
                                "Seleccionar",
                                icon=ft.Icons.EDIT,
                                on_click=lambda e, p=plan: seleccionar(p)
                            )
                        ),
                        ft.DataCell(ft.Text(str(plan.get("id_programacion", "")))),
                        ft.DataCell(ft.Text(str(plan.get("nombre_equipo", "")))),
                        ft.DataCell(ft.Text(
                            str(plan.get("actividad", ""))[:55] + "..."
                            if len(str(plan.get("actividad", ""))) > 55
                            else str(plan.get("actividad", ""))
                        )),
                        ft.DataCell(ft.Text(str(plan.get("tipo", "")))),
                        ft.DataCell(ft.Text(str(plan.get("tipo_mp", "")))),
                        ft.DataCell(ft.Text(str(plan.get("prioridad", "")))),
                        ft.DataCell(ft.Text(str(plan.get("fecha_sugerida", "")))),
                        ft.DataCell(ft.Text(str(plan.get("tiempo_estandar_min", "") or "—"))),
                        ft.DataCell(ft.Text(str(plan.get("estado_plan", "")))),
                    ]
                )
            )

        page.update()

    # ==========================
    # SELECCIONAR PLAN
    # ==========================

    def seleccionar(plan):
        id_seleccionado["id"] = plan["id_programacion"]

        txt_detalle_equipo.value     = str(plan.get("nombre_equipo", ""))
        txt_detalle_actividad.value  = str(plan.get("actividad", ""))
        txt_detalle_tipo.value       = str(plan.get("tipo", ""))
        txt_detalle_tipo_mp.value    = str(plan.get("tipo_mp", ""))
        txt_detalle_prioridad.value  = str(plan.get("prioridad", ""))
        txt_detalle_frecuencia.value = str(plan.get("frecuencia_dias", ""))
        txt_detalle_fecha.value      = str(plan.get("fecha_sugerida", ""))
        txt_detalle_tiempo.value     = str(plan.get("tiempo_estandar_min", "") or "")
        txt_detalle_insumos.value    = str(plan.get("insumos_necesarios", "") or "")
        txt_detalle_epp.value        = str(plan.get("epp", "") or "")

        dd_estado.value              = str(plan.get("estado_plan", ""))
        combo_tecnico.value          = None
        txt_fecha_ejecucion.value    = str(plan.get("fecha_sugerida", ""))

        page.update()

    # ==========================
    # GUARDAR ASIGNACIÓN
    # ==========================

    def guardar_asignacion(e):
        if id_seleccionado["id"] is None:
            page.snack_bar = ft.SnackBar(
                ft.Text("Seleccione un plan de la tabla primero")
            )
            page.snack_bar.open = True
            page.update()
            return

        if not dd_estado.value:
            page.snack_bar = ft.SnackBar(
                ft.Text("Seleccione un estado para el plan")
            )
            page.snack_bar.open = True
            page.update()
            return

        datos = (
            combo_tecnico.value if combo_tecnico.value else None,
            txt_fecha_ejecucion.value if txt_fecha_ejecucion.value else None,
            dd_estado.value
        )

        ok = asignar_tecnico_plan(id_seleccionado["id"], datos)

        if ok:
            page.snack_bar = ft.SnackBar(ft.Text("Plan actualizado correctamente"))
        else:
            page.snack_bar = ft.SnackBar(ft.Text("Error al actualizar el plan"))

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
                    "Programación de Mantenimiento",
                    size=26,
                    weight=ft.FontWeight.BOLD
                ),

                # PANEL DE ASIGNACIÓN
                ft.Card(
                    content=ft.Container(
                        padding=20,
                        content=ft.Column(
                            controls=[

                                ft.Text(
                                    "Detalle del plan seleccionado",
                                    size=16,
                                    weight=ft.FontWeight.W_600,
                                    color="bluegrey700"
                                ),

                                ft.ResponsiveRow([
                                    ft.Container(col={"md": 6}, content=txt_detalle_equipo),
                                    ft.Container(col={"md": 6}, content=txt_detalle_actividad),
                                ]),

                                ft.ResponsiveRow([
                                    ft.Container(col={"md": 3}, content=txt_detalle_tipo),
                                    ft.Container(col={"md": 3}, content=txt_detalle_tipo_mp),
                                    ft.Container(col={"md": 3}, content=txt_detalle_prioridad),
                                    ft.Container(col={"md": 3}, content=txt_detalle_frecuencia),
                                ]),

                                ft.ResponsiveRow([
                                    ft.Container(col={"md": 6}, content=txt_detalle_fecha),
                                    ft.Container(col={"md": 6}, content=txt_detalle_tiempo),
                                ]),

                                ft.ResponsiveRow([
                                    ft.Container(col={"md": 6}, content=txt_detalle_insumos),
                                    ft.Container(col={"md": 6}, content=txt_detalle_epp),
                                ]),

                                ft.Divider(),

                                ft.Text(
                                    "Asignación",
                                    size=16,
                                    weight=ft.FontWeight.W_600,
                                    color="bluegrey700"
                                ),

                                ft.ResponsiveRow([
                                    ft.Container(col={"md": 4}, content=combo_tecnico),
                                    ft.Container(col={"md": 4}, content=txt_fecha_ejecucion),
                                    ft.Container(col={"md": 4}, content=dd_estado),
                                ]),

                                ft.Row(
                                    controls=[
                                        ft.ElevatedButton(
                                            "Guardar",
                                            on_click=guardar_asignacion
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
                    "Planes de Mantenimiento",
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