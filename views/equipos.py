import flet as ft

from database.connection import (
    obtener_equipos,
    agregar_equipo,
    actualizar_equipo,
    eliminar_equipo
)

from views.layout import menu_lateral


def equipos_view(page: ft.Page, navegar_a):

    id_seleccionado = {"id": None}

    # ==========================
    # CAMPOS DEL FORMULARIO
    # ==========================
    tf_style = {"dense": True, "expand": True}

    txt_codigo = ft.TextField(label="Código Inventario", **tf_style)
    txt_nombre = ft.TextField(label="Nombre Equipo", **tf_style)

    txt_ubicacion = ft.TextField(label="Ubicación", **tf_style)

    txt_tipo = ft.Dropdown(
        label="Tipo Equipo",
        options=[
            ft.dropdown.Option("Medico"),
            ft.dropdown.Option("No Medico")
        ],
        **tf_style
    )

    txt_marca = ft.TextField(label="Marca", **tf_style)
    txt_modelo = ft.TextField(label="Modelo", **tf_style)
    txt_serie = ft.TextField(label="No. Serie", **tf_style)
    txt_criticidad = ft.TextField(label="Criticidad", **tf_style)

    txt_estado_actual = ft.Dropdown(
        label="Estado Actual",
        options=[
            ft.dropdown.Option("Operativo"),
            ft.dropdown.Option("No Operativo")
        ],
        **tf_style
    )

    txt_fecha_compra = ft.TextField(
        label="Fecha Compra",
        hint_text="AAAA-MM-DD",
        expand=True,
        dense=True
    )

    txt_fecha_instalacion = ft.TextField(
        label="Fecha Instalación",
        hint_text="AAAA-MM-DD",
        expand=True,
        dense=True
    )

    txt_garantia = ft.TextField(
        label="Garantía Hasta",
        hint_text="AAAA-MM-DD",
        expand=True,
        dense=True
    )

    txt_estado = ft.Dropdown(
        label="Estado",
        options=[
            ft.dropdown.Option("Activo"),
            ft.dropdown.Option("Inactivo")
        ],
        **tf_style
    )

    # ==========================
    # TABLA DE DATOS
    # ==========================
    tabla_equipos = ft.DataTable(
        columns=[
            ft.DataColumn(ft.Text("Editar",             weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("ID",                 weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("Inventario",         weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("Nombre",             weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("Ubicación",          weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("Tipo",               weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("Marca",              weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("Modelo",             weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("Serie",              weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("Criticidad",         weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("Estado Actual",      weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("Fecha Compra",       weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("Fecha Instalación",  weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("Garantía",           weight=ft.FontWeight.BOLD)),
            ft.DataColumn(ft.Text("Estado",             weight=ft.FontWeight.BOLD)),
        ],
        rows=[],
        heading_row_color="surface_variant",
        show_checkbox_column=False,
    )

    # ==========================
    # LIMPIAR CAMPOS
    # ==========================
    def limpiar():
        id_seleccionado["id"] = None
        txt_codigo.value = ""
        txt_nombre.value = ""
        txt_ubicacion.value = ""
        txt_tipo.value = None
        txt_marca.value = ""
        txt_modelo.value = ""
        txt_serie.value = ""
        txt_criticidad.value = ""
        txt_estado_actual.value = None
        txt_fecha_compra.value = ""
        txt_fecha_instalacion.value = ""
        txt_garantia.value = ""
        txt_estado.value = None
        page.update()

    # ==========================
    # CARGAR TABLA
    # ==========================
    def cargar_datos():
        tabla_equipos.rows.clear()
        equipos = obtener_equipos()

        for eq in equipos:
            tabla_equipos.rows.append(
                ft.DataRow(
                    cells=[
                        ft.DataCell(
                            ft.ElevatedButton(
                                "Seleccionar",
                                icon=ft.Icons.EDIT,
                                on_click=lambda e, equipo=eq: seleccionar(equipo)
                            )
                        ),
                        ft.DataCell(ft.Text(str(eq.get("id_equipo", "")))),
                        ft.DataCell(ft.Text(str(eq.get("codigo_inventario", "")))),
                        ft.DataCell(ft.Text(str(eq.get("nombre_equipo", "")))),
                        ft.DataCell(ft.Text(str(eq.get("ubicacion", "")))),
                        ft.DataCell(ft.Text(str(eq.get("tipo_equipo", "")))),
                        ft.DataCell(ft.Text(str(eq.get("marca", "")))),
                        ft.DataCell(ft.Text(str(eq.get("modelo", "")))),
                        ft.DataCell(ft.Text(str(eq.get("no_serie", "")))),
                        ft.DataCell(ft.Text(str(eq.get("criticidad", "")))),
                        ft.DataCell(ft.Text(str(eq.get("estado_actual", "")))),
                        ft.DataCell(ft.Text(str(eq.get("fecha_compra", "")))),
                        ft.DataCell(ft.Text(str(eq.get("fecha_instalacion", "")))),
                        ft.DataCell(ft.Text(str(eq.get("garantia_hasta", "")))),
                        ft.DataCell(ft.Text(str(eq.get("estado", ""))))
                    ]
                )
            )
        page.update()

    # ==========================
    # SELECCIONAR
    # ==========================
    def seleccionar(equipo):
        id_seleccionado["id"] = equipo["id_equipo"]
        txt_codigo.value = str(equipo.get("codigo_inventario", ""))
        txt_nombre.value = str(equipo.get("nombre_equipo", ""))
        txt_ubicacion.value = str(equipo.get("ubicacion", ""))
        txt_tipo.value = str(equipo.get("tipo_equipo", ""))
        txt_marca.value = str(equipo.get("marca", ""))
        txt_modelo.value = str(equipo.get("modelo", ""))
        txt_serie.value = str(equipo.get("no_serie", ""))
        txt_criticidad.value = str(equipo.get("criticidad", ""))
        txt_estado_actual.value = str(equipo.get("estado_actual", ""))
        txt_fecha_compra.value = str(equipo.get("fecha_compra")) if equipo.get("fecha_compra") else ""
        txt_fecha_instalacion.value = str(equipo.get("fecha_instalacion")) if equipo.get("fecha_instalacion") else ""
        txt_garantia.value = str(equipo.get("garantia_hasta")) if equipo.get("garantia_hasta") else ""
        txt_estado.value = str(equipo.get("estado", ""))
        page.update()

    # ==========================
    # ACCIONES CRUD
    # ==========================
    def guardar(e):
        if not txt_codigo.value or not txt_nombre.value:
            page.snack_bar = ft.SnackBar(
                ft.Text("Complete los campos obligatorios: Código y Nombre")
            )
            page.snack_bar.open = True
            page.update()
            return

        datos = (
            txt_codigo.value, txt_nombre.value, txt_ubicacion.value, txt_tipo.value,
            txt_marca.value, txt_modelo.value, txt_serie.value, txt_criticidad.value,
            txt_estado_actual.value,
            txt_fecha_compra.value if txt_fecha_compra.value else None,
            txt_fecha_instalacion.value if txt_fecha_instalacion.value else None,
            txt_garantia.value if txt_garantia.value else None,
            txt_estado.value
        )

        if id_seleccionado["id"] is None:
            ok = agregar_equipo(datos)
            mensaje = "Equipo agregado correctamente"
        else:
            ok = actualizar_equipo(id_seleccionado["id"], datos)
            mensaje = "Equipo actualizado correctamente"

        if ok:
            page.snack_bar = ft.SnackBar(ft.Text(mensaje))
            page.snack_bar.open = True
            limpiar()
            cargar_datos()

        page.update()

    def eliminar(e):
        if id_seleccionado["id"] is None:
            page.snack_bar = ft.SnackBar(
                ft.Text("Seleccione un equipo para eliminar")
            )
            page.snack_bar.open = True
            page.update()
            return

        if eliminar_equipo(id_seleccionado["id"]):
            page.snack_bar = ft.SnackBar(ft.Text("Equipo eliminado"))
            page.snack_bar.open = True
            limpiar()
            cargar_datos()

        page.update()

    cargar_datos()

    # ==========================
    # DISEÑO DE LA INTERFAZ
    # ==========================
    contenido = ft.Container(
        expand=True,
        padding=20,
        content=ft.Column(
            expand=True,
            controls=[

                ft.Text(
                    "Gestión de Inventario",
                    size=26,
                    weight=ft.FontWeight.BOLD
                ),

                ft.Card(
                    content=ft.Container(
                        padding=20,
                        content=ft.Column(
                            controls=[

                                ft.Text(
                                    "Registro de Activos y Equipamiento",
                                    size=16,
                                    weight=ft.FontWeight.W_600,
                                    color="bluegrey700"
                                ),

                                ft.ResponsiveRow([
                                    ft.Container(col={"md": 4}, content=txt_codigo),
                                    ft.Container(col={"md": 4}, content=txt_nombre),
                                    ft.Container(col={"md": 4}, content=txt_tipo),
                                ]),

                                ft.ResponsiveRow([
                                    ft.Container(col={"md": 4}, content=txt_ubicacion),
                                    ft.Container(col={"md": 4}, content=txt_marca),
                                    ft.Container(col={"md": 4}, content=txt_modelo),
                                ]),

                                ft.ResponsiveRow([
                                    ft.Container(col={"md": 4}, content=txt_serie),
                                    ft.Container(col={"md": 4}, content=txt_criticidad),
                                    ft.Container(col={"md": 4}, content=txt_estado_actual),
                                ]),

                                ft.ResponsiveRow([
                                    ft.Container(col={"md": 3}, content=txt_fecha_compra),
                                    ft.Container(col={"md": 3}, content=txt_fecha_instalacion),
                                    ft.Container(col={"md": 3}, content=txt_garantia),
                                    ft.Container(col={"md": 3}, content=txt_estado),
                                ]),

                                ft.Row(
                                    controls=[
                                        ft.ElevatedButton(
                                            "Guardar",
                                            on_click=guardar
                                        ),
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
                    "Lista de Equipos Registrados",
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
                                [tabla_equipos],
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