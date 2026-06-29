import flet as ft

from database.connection import (
    obtener_planes,
    agregar_plan,
    actualizar_plan,
    eliminar_plan,
    obtener_equipos_dropdown,
    obtener_procedimientos_dropdown
)

from views.layout import menu_lateral


def calendario_mantenimiento_view(page: ft.Page, navegar_a):

    id_seleccionado = {"id": None}

    # ==========================
    # DROPDOWNS DE REFERENCIA
    # ==========================

    equipos      = obtener_equipos_dropdown()
    procedimientos = obtener_procedimientos_dropdown()

    combo_equipo = ft.Dropdown(
        label="Equipo",
        expand=True,
        options=[
            ft.dropdown.Option(
                key=str(e["id_equipo"]),
                text=f'{e["codigo_inventario"]} - {e["nombre_equipo"]}'
            )
            for e in equipos
        ]
    )

    combo_procedimiento = ft.Dropdown(
        label="Procedimiento",
        expand=True,
        options=[
            ft.dropdown.Option(
                key=str(p["id_proce"]),
                text=f'{p["tipo_equipo"]} — {p["actividad"]}'
            )
            for p in procedimientos
        ]
    )

    # ==========================
    # CAMPOS DEL FORMULARIO
    # ==========================

    txt_actividad = ft.TextField(
        label="Actividad",
        expand=True,
        dense=True
    )

    txt_insumos = ft.TextField(
        label="Insumos necesarios",
        multiline=True,
        min_lines=2,
        max_lines=4,
        expand=True
    )

    txt_herramientas = ft.TextField(
        label="Herramientas",
        multiline=True,
        min_lines=2,
        max_lines=4,
        expand=True
    )

    txt_epp = ft.TextField(
        label="EPP",
        multiline=True,
        min_lines=2,
        max_lines=4,
        expand=True
    )

    txt_frecuencia_dias = ft.TextField(
        label="Frecuencia (días)",
        expand=True,
        dense=True,
        hint_text="Ej: 90"
    )

    txt_fecha_sugerida = ft.TextField(
        label="Fecha sugerida",
        expand=True,
        dense=True,
        hint_text="AAAA-MM-DD"
    )

    txt_tiempo_estandar = ft.TextField(
        label="Tiempo estándar (min)",
        expand=True,
        dense=True,
        hint_text="Ej: 120"
    )

    dd_tipo = ft.Dropdown(
        label="Tipo",
        expand=True,
        options=[
            ft.dropdown.Option("Preventivo"),
            ft.dropdown.Option("Correctivo"),
            ft.dropdown.Option("Inspección")
        ]
    )

    dd_tipo_mp = ft.Dropdown(
        label="Tipo MP",
        expand=True,
        options=[
            ft.dropdown.Option("MP-BTF"),
            ft.dropdown.Option("MP-BCO"),
            ft.dropdown.Option("MP-BCF"),
            ft.dropdown.Option("MP-BINSP"),
            ft.dropdown.Option("MP-Anualizado"),
            ft.dropdown.Option("Otro")
        ]
    )

    dd_prioridad = ft.Dropdown(
        label="Prioridad",
        expand=True,
        options=[
            ft.dropdown.Option("Baja"),
            ft.dropdown.Option("Media"),
            ft.dropdown.Option("Alta"),
            ft.dropdown.Option("Urgente")
        ]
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
    # TABLA
    # ==========================

    tabla = ft.DataTable(
        expand=True,
        columns=[
            ft.DataColumn(ft.Text("Acción",          weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("ID",              weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("Equipo",          weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("Procedimiento",   weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("Actividad",       weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("Tipo",            weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("Tipo MP",         weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("Prioridad",       weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("Frecuencia días", weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("Fecha sugerida",  weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("Tiempo (min)",    weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("Estado",          weight=ft.FontWeight.BOLD)),
        ],
        rows=[]
    )

    # ==========================
    # LIMPIAR
    # ==========================

    def limpiar():
        id_seleccionado["id"] = None
        combo_equipo.value = None
        combo_procedimiento.value = None
        txt_actividad.value = ""
        txt_insumos.value = ""
        txt_herramientas.value = ""
        txt_epp.value = ""
        txt_frecuencia_dias.value = ""
        txt_fecha_sugerida.value = ""
        txt_tiempo_estandar.value = ""
        dd_tipo.value = None
        dd_tipo_mp.value = None
        dd_prioridad.value = None
        dd_estado.value = None
        page.update()

    # ==========================
    # CARGAR TABLA
    # ==========================

    def cargar_datos():
        tabla.rows.clear()
        planes = obtener_planes()

        # Mapas para mostrar nombre en lugar de ID
        mapa_equipos = {
            str(e["id_equipo"]): f'{e["codigo_inventario"]} - {e["nombre_equipo"]}'
            for e in equipos
        }
        mapa_proced = {
            str(p["id_proce"]): p["actividad"]
            for p in procedimientos
        }

        for plan in planes:
            prioridad = str(plan.get("prioridad", ""))
            color_prioridad = {
    "Urgente": "#FFCDD2",
    "Alta":    "#FFE0B2",
    "Media":   "#FFF9C4",
    "Baja":    "#C8E6C9"
}.get(prioridad, None)

            tabla.rows.append(
                ft.DataRow(
                    color=color_prioridad,
                    cells=[
                        ft.DataCell(
                            ft.ElevatedButton(
                                "Seleccionar",
                                icon=ft.Icons.EDIT,
                                on_click=lambda e, p=plan: seleccionar(p)
                            )
                        ),
                        ft.DataCell(ft.Text(str(plan.get("id_programacion", "")))),
                        ft.DataCell(ft.Text(
                            mapa_equipos.get(str(plan.get("id_equipo", "")), str(plan.get("id_equipo", "")))
                        )),
                        ft.DataCell(ft.Text(
                            mapa_proced.get(str(plan.get("id_procedimiento", "")), "—")
                        )),
                        ft.DataCell(ft.Text(
                            str(plan.get("actividad", ""))[:60] + "..."
                            if len(str(plan.get("actividad", ""))) > 60
                            else str(plan.get("actividad", ""))
                        )),
                        ft.DataCell(ft.Text(str(plan.get("tipo", "")))),
                        ft.DataCell(ft.Text(str(plan.get("tipo_mp", "")))),
                        ft.DataCell(ft.Text(str(plan.get("prioridad", "")))),
                        ft.DataCell(ft.Text(str(plan.get("frecuencia_dias", "")))),
                        ft.DataCell(ft.Text(str(plan.get("fecha_sugerida", "")))),
                        ft.DataCell(ft.Text(str(plan.get("tiempo_estandar_min", "")))),
                        ft.DataCell(ft.Text(str(plan.get("estado_plan", "")))),
                    ]
                )
            )

        page.update()

    # ==========================
    # SELECCIONAR
    # ==========================

    def seleccionar(plan):
        id_seleccionado["id"] = plan["id_programacion"]
        combo_equipo.value = str(plan.get("id_equipo", ""))
        combo_procedimiento.value = str(plan.get("id_procedimiento", "")) if plan.get("id_procedimiento") else None
        txt_actividad.value = str(plan.get("actividad", ""))
        txt_insumos.value = str(plan.get("insumos_necesarios", "") or "")
        txt_herramientas.value = str(plan.get("herramientas", "") or "")
        txt_epp.value = str(plan.get("epp", "") or "")
        txt_frecuencia_dias.value = str(plan.get("frecuencia_dias", ""))
        txt_fecha_sugerida.value = str(plan.get("fecha_sugerida", ""))
        txt_tiempo_estandar.value = str(plan.get("tiempo_estandar_min", "") or "")
        dd_tipo.value = str(plan.get("tipo", ""))
        dd_tipo_mp.value = str(plan.get("tipo_mp", ""))
        dd_prioridad.value = str(plan.get("prioridad", ""))
        dd_estado.value = str(plan.get("estado_plan", ""))
        page.update()

    # ==========================
    # GUARDAR (AGREGAR O MODIFICAR)
    # ==========================

    def guardar_plan(e):
        if not combo_equipo.value or not txt_actividad.value or not txt_fecha_sugerida.value:
            page.snack_bar = ft.SnackBar(
                ft.Text("Complete los campos obligatorios: Equipo, Actividad y Fecha sugerida")
            )
            page.snack_bar.open = True
            page.update()
            return

        datos = (
            combo_equipo.value,
            combo_procedimiento.value if combo_procedimiento.value else None,
            txt_actividad.value,
            txt_insumos.value,
            txt_herramientas.value,
            txt_epp.value,
            int(txt_frecuencia_dias.value) if txt_frecuencia_dias.value else 365,
            txt_fecha_sugerida.value,
            dd_tipo.value or "Preventivo",
            dd_tipo_mp.value or "Otro",
            dd_prioridad.value or "Media",
            int(txt_tiempo_estandar.value) if txt_tiempo_estandar.value else None,
            dd_estado.value or "Pendiente"
        )

        if id_seleccionado["id"] is None:
            ok = agregar_plan(datos)
            mensaje = "Plan agregado correctamente"
        else:
            ok = actualizar_plan(id_seleccionado["id"], datos)
            mensaje = "Plan actualizado correctamente"

        if ok:
            page.snack_bar = ft.SnackBar(ft.Text(mensaje))

        page.snack_bar.open = True
        limpiar()
        cargar_datos()
        page.update()

    # ==========================
    # ELIMINAR
    # ==========================

    def eliminar_plan_click(e):
        if id_seleccionado["id"] is None:
            return

        if eliminar_plan(id_seleccionado["id"]):
            page.snack_bar = ft.SnackBar(ft.Text("Plan eliminado"))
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
                    "Cal. de Mantenimiento",
                    size=26,
                    weight=ft.FontWeight.BOLD
                ),

                ft.Card(
                    content=ft.Container(
                        padding=20,
                        content=ft.Column(
                            controls=[

                                ft.Text(
                                    "Registro de Plan de Mantenimiento",
                                    size=16,
                                    weight=ft.FontWeight.W_600,
                                    color="bluegrey700"
                                ),

                                ft.ResponsiveRow([
                                    ft.Container(col={"md": 6}, content=combo_equipo),
                                    ft.Container(col={"md": 6}, content=combo_procedimiento),
                                ]),

                                txt_actividad,

                                ft.ResponsiveRow([
                                    ft.Container(col={"md": 4}, content=dd_tipo),
                                    ft.Container(col={"md": 4}, content=dd_tipo_mp),
                                    ft.Container(col={"md": 4}, content=dd_prioridad),
                                ]),

                                ft.ResponsiveRow([
                                    ft.Container(col={"md": 3}, content=txt_frecuencia_dias),
                                    ft.Container(col={"md": 3}, content=txt_fecha_sugerida),
                                    ft.Container(col={"md": 3}, content=txt_tiempo_estandar),
                                    ft.Container(col={"md": 3}, content=dd_estado),
                                ]),

                                ft.ResponsiveRow([
                                    ft.Container(col={"md": 4}, content=txt_insumos),
                                    ft.Container(col={"md": 4}, content=txt_herramientas),
                                    ft.Container(col={"md": 4}, content=txt_epp),
                                ]),

                                ft.Row(
                                    controls=[
                                        ft.ElevatedButton(
                                            "Guardar",
                                            on_click=guardar_plan
                                        ),
                                        ft.ElevatedButton(
                                            "Eliminar",
                                            on_click=eliminar_plan_click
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
                    "Planes de Mantenimiento Registrados",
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