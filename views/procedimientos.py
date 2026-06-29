import flet as ft

from database.connection import (
    obtener_procedimientos,
    agregar_procedimiento,
    actualizar_procedimiento,
    eliminar_procedimiento
)

from views.layout import menu_lateral


def procedimientos_view(page: ft.Page, navegar_a):

    id_seleccionado = {"id": None}

    # ==========================
    # CAMPOS DEL FORMULARIO
    # ==========================

    txt_tipo_equipo = ft.TextField(
        label="Tipo de Equipo",
        expand=True,
        dense=True
    )

    txt_actividad = ft.TextField(
        label="Actividad",
        expand=True,
        dense=True
    )

    txt_tiempo_estandar = ft.TextField(
        label="Tiempo Estándar",
        expand=True,
        dense=True,
        hint_text="Ej: 2 horas"
    )

    txt_seguridad_epp = ft.TextField(
        label="EPP requerido",
        multiline=True,
        min_lines=3,
        max_lines=5,
        expand=True
    )

    txt_seguridad_medidas = ft.TextField(
        label="Medidas de seguridad",
        multiline=True,
        min_lines=3,
        max_lines=5,
        expand=True
    )

    txt_material_insumos = ft.TextField(
        label="Material / Insumos",
        multiline=True,
        min_lines=3,
        max_lines=5,
        expand=True
    )

    txt_material_repuestos = ft.TextField(
        label="Repuestos / Refacciones",
        multiline=True,
        min_lines=3,
        max_lines=5,
        expand=True
    )

    txt_material_herramienta = ft.TextField(
        label="Herramientas",
        multiline=True,
        min_lines=3,
        max_lines=5,
        expand=True
    )

    txt_pasos = ft.TextField(
        label="Pasos del procedimiento",
        multiline=True,
        min_lines=6,
        max_lines=12,
        expand=True,
        hint_text="1. Paso uno\n2. Paso dos\n3. ..."
    )

    # ==========================
    # TABLA
    # ==========================

    tabla = ft.DataTable(
        expand=True,
        columns=[
            ft.DataColumn(ft.Text("Acción",            weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("ID",                weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("Tipo Equipo",       weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("Actividad",         weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("Tiempo Estándar",   weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("EPP",               weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("Medidas Seguridad", weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("Insumos",           weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("Repuestos",         weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("Herramientas",      weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("Pasos",             weight=ft.FontWeight.BOLD)),
        ],
        rows=[]
    )

    # ==========================
    # LIMPIAR
    # ==========================

    def limpiar():
        id_seleccionado["id"] = None
        txt_tipo_equipo.value = ""
        txt_actividad.value = ""
        txt_tiempo_estandar.value = ""
        txt_seguridad_epp.value = ""
        txt_seguridad_medidas.value = ""
        txt_material_insumos.value = ""
        txt_material_repuestos.value = ""
        txt_material_herramienta.value = ""
        txt_pasos.value = ""
        page.update()

    # ==========================
    # CARGAR TABLA
    # ==========================

    def cargar_datos():
        tabla.rows.clear()
        procedimientos = obtener_procedimientos()

        for proc in procedimientos:
            tabla.rows.append(
                ft.DataRow(
                    cells=[
                        ft.DataCell(
                            ft.ElevatedButton(
                                "Seleccionar",
                                icon=ft.Icons.EDIT,
                                on_click=lambda e, p=proc: seleccionar(p)
                            )
                        ),
                        ft.DataCell(ft.Text(str(proc.get("id_proce", "")))),
                        ft.DataCell(ft.Text(str(proc.get("tipo_equipo", "")))),
                        ft.DataCell(ft.Text(str(proc.get("actividad", "")))),
                        ft.DataCell(ft.Text(str(proc.get("tiempo_estandar", "")))),
                        ft.DataCell(
                            ft.Text(
                                str(proc.get("seguridad_epp", ""))[:60] + "..."
                                if len(str(proc.get("seguridad_epp", ""))) > 60
                                else str(proc.get("seguridad_epp", ""))
                            )
                        ),
                        ft.DataCell(
                            ft.Text(
                                str(proc.get("seguridad_medidas", ""))[:60] + "..."
                                if len(str(proc.get("seguridad_medidas", ""))) > 60
                                else str(proc.get("seguridad_medidas", ""))
                            )
                        ),
                        ft.DataCell(
                            ft.Text(
                                str(proc.get("material_insumos", ""))[:60] + "..."
                                if len(str(proc.get("material_insumos", ""))) > 60
                                else str(proc.get("material_insumos", ""))
                            )
                        ),
                        ft.DataCell(
                            ft.Text(
                                str(proc.get("material_repu_refa", ""))[:60] + "..."
                                if len(str(proc.get("material_repu_refa", ""))) > 60
                                else str(proc.get("material_repu_refa", ""))
                            )
                        ),
                        ft.DataCell(
                            ft.Text(
                                str(proc.get("material_herramienta", ""))[:60] + "..."
                                if len(str(proc.get("material_herramienta", ""))) > 60
                                else str(proc.get("material_herramienta", ""))
                            )
                        ),
                        ft.DataCell(
                            ft.Text(
                                str(proc.get("pasos_procedimiento", ""))[:80] + "..."
                                if len(str(proc.get("pasos_procedimiento", ""))) > 80
                                else str(proc.get("pasos_procedimiento", ""))
                            )
                        ),
                    ]
                )
            )

        page.update()

    # ==========================
    # SELECCIONAR
    # ==========================

    def seleccionar(proc):
        id_seleccionado["id"] = proc["id_proce"]
        txt_tipo_equipo.value = str(proc.get("tipo_equipo", ""))
        txt_actividad.value = str(proc.get("actividad", ""))
        txt_tiempo_estandar.value = str(proc.get("tiempo_estandar", ""))
        txt_seguridad_epp.value = str(proc.get("seguridad_epp", ""))
        txt_seguridad_medidas.value = str(proc.get("seguridad_medidas", ""))
        txt_material_insumos.value = str(proc.get("material_insumos", ""))
        txt_material_repuestos.value = str(proc.get("material_repu_refa", ""))
        txt_material_herramienta.value = str(proc.get("material_herramienta", ""))
        txt_pasos.value = str(proc.get("pasos_procedimiento", ""))
        page.update()

    # ==========================
    # ACCIONES CRUD
    # ==========================

    def guardar_procedimiento(e):
        if not txt_tipo_equipo.value or not txt_actividad.value or not txt_pasos.value:
            page.snack_bar = ft.SnackBar(
                ft.Text("Complete los campos obligatorios: Tipo Equipo, Actividad y Pasos")
            )
            page.snack_bar.open = True
            page.update()
            return

        datos = (
            txt_tipo_equipo.value,
            txt_actividad.value,
            txt_tiempo_estandar.value,
            txt_seguridad_epp.value,
            txt_seguridad_medidas.value,
            txt_material_insumos.value,
            txt_material_repuestos.value,
            txt_material_herramienta.value,
            txt_pasos.value
        )

        if id_seleccionado["id"] is None:
            ok = agregar_procedimiento(datos)
            mensaje = "Procedimiento agregado"
        else:
            ok = actualizar_procedimiento(id_seleccionado["id"], datos)
            mensaje = "Procedimiento actualizado"

        if ok:
            page.snack_bar = ft.SnackBar(ft.Text(mensaje))

        page.snack_bar.open = True
        limpiar()
        cargar_datos()
        page.update()

    def borrar_procedimiento(e):
        if id_seleccionado["id"] is None:
            return

        if eliminar_procedimiento(id_seleccionado["id"]):
            page.snack_bar = ft.SnackBar(ft.Text("Procedimiento eliminado"))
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
                    "Gestión de Procedimientos de Mantenimiento",
                    size=26,
                    weight=ft.FontWeight.BOLD
                ),

                ft.Card(
                    content=ft.Container(
                        padding=20,
                        content=ft.Column(
                            controls=[

                                ft.ResponsiveRow([
                                    ft.Container(col={"md": 5}, content=txt_tipo_equipo),
                                    ft.Container(col={"md": 5}, content=txt_actividad),
                                    ft.Container(col={"md": 2}, content=txt_tiempo_estandar),
                                ]),

                                ft.ResponsiveRow([
                                    ft.Container(col={"md": 6}, content=txt_seguridad_epp),
                                    ft.Container(col={"md": 6}, content=txt_seguridad_medidas),
                                ]),

                                ft.ResponsiveRow([
                                    ft.Container(col={"md": 4}, content=txt_material_insumos),
                                    ft.Container(col={"md": 4}, content=txt_material_repuestos),
                                    ft.Container(col={"md": 4}, content=txt_material_herramienta),
                                ]),

                                txt_pasos,

                                ft.Row(
                                    controls=[
                                        ft.ElevatedButton(
                                            "Guardar",
                                            on_click=guardar_procedimiento
                                        ),
                                        ft.ElevatedButton(
                                            "Eliminar",
                                            on_click=borrar_procedimiento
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

                ft.Container(
                    expand=True,
                    content=ft.Column(
                        expand=True,
                        scroll=ft.ScrollMode.AUTO,
                        controls=[
                            ft.Text(
                                "Lista de Procedimientos Registrados",
                                size=16,
                                weight=ft.FontWeight.W_600,
                                color="bluegrey700"
                            ),
                            ft.Container(
                                border=ft.Border.all(1, "black12"),
                                border_radius=6,
                                bgcolor="white",
                                padding=10,
                                content=ft.Column(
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