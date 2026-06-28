import flet as ft

from views.layout import menu_lateral

from database.connection import (
    obtener_ficha_tecnica,
    obtener_fichas_con_equipo,
    agregar_ficha_tecnica,
    actualizar_ficha_tecnica,
    eliminar_ficha_tecnica,
    obtener_equipos_dropdown,
    obtener_equipo_por_id,
    obtener_ficha_por_equipo
)

def fichas_tecnicas_view(page, navegar_a):

        ficha_seleccionada = {"id": None}
        equipos = obtener_equipos_dropdown()

        # =========================
        # CONTROLES
        # =========================

        txt_funcion = ft.TextField(label="Función del equipo", multiline=True, min_lines=3, max_lines=5, expand=True)
        txt_caracteristicas = ft.TextField(label="Características técnicas", multiline=True, min_lines=3, max_lines=5, expand=True)

        txt_peso = ft.TextField(label="Peso", expand=True)
        txt_altura = ft.TextField(label="Altura", expand=True)
        txt_ancho = ft.TextField(label="Ancho", expand=True)
        txt_largo = ft.TextField(label="Largo", expand=True)

        txt_refacciones = ft.TextField(label="Refacciones críticas", multiline=True, min_lines=2, max_lines=4)
        txt_insumos = ft.TextField(label="Insumos", multiline=True, min_lines=2, max_lines=4)

        combo_proveedor = ft.Dropdown(
            label="Tipo proveedor",
            options=[
                ft.dropdown.Option("Interno"),
                ft.dropdown.Option("Externo"),
                ft.dropdown.Option("Ambos")
            ]
        )

        txt_nombre_proveedor = ft.TextField(label="Proveedor mantenimiento")
        txt_proveedor_refacciones = ft.TextField(label="Proveedor refacciones")
        txt_proveedor_insumos = ft.TextField(label="Proveedor insumos")

        txt_estado = ft.TextField(label="Estado observado", multiline=True, min_lines=3, max_lines=5)
        txt_elaboro = ft.TextField(label="Elaboró")

        txt_fecha_elaboracion = ft.TextField(label="Fecha elaboración (YYYY-MM-DD)")
        txt_fecha_revision = ft.TextField(label="Fecha revisión (YYYY-MM-DD)")

        txt_no_ficha = ft.TextField(label="No. Ficha")

        txt_codigo = ft.TextField(label="Código Inventario", read_only=True)
        txt_nombre = ft.TextField(label="Nombre", read_only=True)
        txt_tipo_equipo = ft.TextField(label="Tipo Equipo", read_only=True)

        txt_marca = ft.TextField(label="Marca", read_only=True)
        txt_modelo = ft.TextField(label="Modelo", read_only=True)
        txt_serie = ft.TextField(label="No. Serie", read_only=True)

        txt_fabricante = ft.TextField(label="Fabricante")
        txt_ubicacion = ft.TextField(label="Ubicación")

        txt_fecha_compra = ft.TextField(label="Fecha Compra")
        txt_fecha_instalacion = ft.TextField(label="Fecha Instalación")
        txt_garantia = ft.TextField(label="Garantía")

        txt_descripcion = ft.TextField(
            label="Descripción",
            multiline=True,
            min_lines=3
        )

        txt_tipo_mant = ft.TextField(label="Tipo mantenimiento")
        txt_frecuencia = ft.TextField(label="Frecuencia")

        txt_refacciones_criticas = ft.TextField(
            label="Refacciones críticas",
            multiline=True,
            min_lines=3
        )

        txt_proveedor_mantenimiento = ft.TextField(
            label="Proveedor mantenimiento"
        )

        txt_herramienta = ft.TextField(
            label="Herramienta",
            multiline=True,
            min_lines=2
        )

        txt_epp = ft.TextField(
            label="EPP",
            multiline=True,
            min_lines=2
        )

        txt_observaciones = ft.TextField(
            label="Observaciones",
            multiline=True,
            min_lines=3
        )
        # =========================
        # CARGAR FICHA
        # =========================

        def limpiar_formulario():

            ficha_seleccionada["id"] = None

            combo_equipo.value = None

            txt_no_ficha.value = ""

            txt_codigo.value = ""
            txt_nombre.value = ""
            txt_tipo_equipo.value = ""
            txt_marca.value = ""
            txt_modelo.value = ""
            txt_serie.value = ""
            txt_fabricante.value = ""
            txt_ubicacion.value = ""

            txt_fecha_compra.value = ""
            txt_fecha_instalacion.value = ""
            txt_garantia.value = ""

            txt_fecha_elaboracion.value = ""
            txt_fecha_revision.value = ""

            txt_funcion.value = ""
            txt_caracteristicas.value = ""
            txt_descripcion.value = ""

            txt_peso.value = ""
            txt_altura.value = ""
            txt_ancho.value = ""
            txt_largo.value = ""

            txt_tipo_mant.value = ""
            txt_frecuencia.value = ""

            txt_refacciones_criticas.value = ""
            txt_refacciones.value = ""
            txt_insumos.value = ""

            txt_proveedor_mantenimiento.value = ""
            txt_proveedor_refacciones.value = ""
            txt_proveedor_insumos.value = ""

            txt_herramienta.value = ""
            txt_epp.value = ""

            txt_observaciones.value = ""

            page.update()

        def seleccionar_ficha(id_ficha):

            ficha = obtener_ficha_tecnica(id_ficha)

            if not ficha:
                return

            ficha_seleccionada["id"] = id_ficha

            combo_equipo.value = str(
                ficha.get("id_equipo", "")
            )

            txt_no_ficha.value = ficha.get("no_ficha", "")

            txt_codigo.value = ficha.get("codigo_inventario", "")
            txt_nombre.value = ficha.get("nombre", "")
            txt_tipo_equipo.value = ficha.get("tipo_equipo", "")
            txt_marca.value = ficha.get("marca", "")
            txt_modelo.value = ficha.get("modelo", "")
            txt_serie.value = ficha.get("no_serie", "")
            txt_fabricante.value = ficha.get("fabricante", "")
            txt_ubicacion.value = ficha.get("ubicacion", "")

            txt_fecha_compra.value = str(
                ficha.get("fecha_compra", "") or ""
            )

            txt_fecha_instalacion.value = str(
                ficha.get("fecha_instalacion", "") or ""
            )

            txt_garantia.value = str(
                ficha.get("garantia", "") or ""
            )

            txt_fecha_elaboracion.value = str(
                ficha.get("fecha_elaboracion", "") or ""
            )

            txt_fecha_revision.value = str(
                ficha.get("fecha_revision", "") or ""
            )

            txt_funcion.value = ficha.get("funcion", "")
            txt_caracteristicas.value = ficha.get(
                "caracteristicas_tec", ""
            )

            txt_descripcion.value = ficha.get(
                "descripcion", ""
            )

            txt_peso.value = str(
                ficha.get("peso", "") or ""
            )

            txt_altura.value = str(
                ficha.get("altura", "") or ""
            )

            txt_ancho.value = str(
                ficha.get("ancho", "") or ""
            )

            txt_largo.value = str(
                ficha.get("largo", "") or ""
            )

            txt_tipo_mant.value = ficha.get(
                "tipo_mant", ""
            )

            txt_frecuencia.value = ficha.get(
                "frecuencia", ""
            )

            txt_refacciones_criticas.value = ficha.get(
                "refacciones_criticas", ""
            )

            txt_refacciones.value = ficha.get(
                "refacciones", ""
            )

            txt_insumos.value = ficha.get(
                "insumos", ""
            )

            txt_proveedor_mantenimiento.value = ficha.get(
                "proveedor_mantenimiento", ""
            )

            txt_proveedor_refacciones.value = ficha.get(
                "proveedor_refacciones", ""
            )

            txt_proveedor_insumos.value = ficha.get(
                "proveedor_insumos", ""
            )

            txt_herramienta.value = ficha.get(
                "herramienta", ""
            )

            txt_epp.value = ficha.get(
                "epp", ""
            )

            txt_observaciones.value = ficha.get(
                "observaciones", ""
            )

            page.update()

        def obtener_datos():

            return (

                txt_codigo.value,
                txt_tipo_equipo.value,
                txt_no_ficha.value,
                txt_nombre.value,

                txt_fecha_elaboracion.value or None,
                txt_fecha_revision.value or None,

                txt_marca.value,
                txt_serie.value,
                txt_modelo.value,
                txt_fabricante.value,

                txt_funcion.value,
                txt_ubicacion.value,

                txt_fecha_compra.value or None,
                txt_fecha_instalacion.value or None,

                txt_garantia.value,

                txt_peso.value or None,
                txt_altura.value or None,
                txt_ancho.value or None,
                txt_largo.value or None,

                txt_caracteristicas.value,

                txt_refacciones_criticas.value,
                txt_insumos.value,

                txt_proveedor_mantenimiento.value,
                txt_proveedor_insumos.value,
                txt_proveedor_refacciones.value,

                txt_observaciones.value,

                txt_tipo_mant.value,
                txt_frecuencia.value,

                txt_descripcion.value,
                txt_herramienta.value,
                txt_epp.value,

                txt_refacciones.value,

                combo_equipo.value
            )

        def agregar(e):

            if not combo_equipo.value:

                page.snack_bar = ft.SnackBar(
                    content=ft.Text("Seleccione un equipo")
                )

                page.snack_bar.open = True
                page.update()
                return

            if agregar_ficha_tecnica(obtener_datos()):

                cargar_tabla()
                limpiar_formulario()

                page.snack_bar = ft.SnackBar(
                    content=ft.Text(
                        "Ficha agregada correctamente"
                    )
                )

                page.snack_bar.open = True
                page.update()

        def modificar(e):

            if ficha_seleccionada["id"] is None:
                return

            if actualizar_ficha_tecnica(
                ficha_seleccionada["id"],
                obtener_datos()
            ):

                cargar_tabla()

                page.snack_bar = ft.SnackBar(
                    content=ft.Text(
                        "Ficha actualizada"
                    )
                )

                page.snack_bar.open = True
                page.update()
        
        def eliminar(e):

            if ficha_seleccionada["id"] is None:
                return

            eliminar_ficha_tecnica(
                ficha_seleccionada["id"]
            )

            cargar_tabla()

            limpiar_formulario()

            page.snack_bar = ft.SnackBar(
                content=ft.Text(
                    "Ficha eliminada"
                )
            )

            page.snack_bar.open = True
            page.update()


        tabla_fichas = ft.DataTable(
            columns=[
                ft.DataColumn(ft.Text("Ver",        weight=ft.FontWeight.BOLD)),
                ft.DataColumn(ft.Text("ID",         weight=ft.FontWeight.BOLD)),
                ft.DataColumn(ft.Text("No. Ficha",  weight=ft.FontWeight.BOLD)),
                ft.DataColumn(ft.Text("Inventario", weight=ft.FontWeight.BOLD)),
                ft.DataColumn(ft.Text("Nombre",     weight=ft.FontWeight.BOLD)),
                ft.DataColumn(ft.Text("Tipo Equipo",weight=ft.FontWeight.BOLD)),
                ft.DataColumn(ft.Text("Marca",      weight=ft.FontWeight.BOLD)),
                ft.DataColumn(ft.Text("Modelo",     weight=ft.FontWeight.BOLD)),
                ft.DataColumn(ft.Text("No. Serie",  weight=ft.FontWeight.BOLD)),
                ft.DataColumn(ft.Text("Fabricante", weight=ft.FontWeight.BOLD)),
                ft.DataColumn(ft.Text("Ubicación",  weight=ft.FontWeight.BOLD)),
                ft.DataColumn(ft.Text("F. Compra",  weight=ft.FontWeight.BOLD)),
                ft.DataColumn(ft.Text("F. Instal.", weight=ft.FontWeight.BOLD)),
                ft.DataColumn(ft.Text("Garantía",   weight=ft.FontWeight.BOLD)),
                ft.DataColumn(ft.Text("Función",    weight=ft.FontWeight.BOLD)),
                ft.DataColumn(ft.Text("Características", weight=ft.FontWeight.BOLD)),
                ft.DataColumn(ft.Text("Descripción",weight=ft.FontWeight.BOLD)),
                ft.DataColumn(ft.Text("Peso",       weight=ft.FontWeight.BOLD)),
                ft.DataColumn(ft.Text("Altura",     weight=ft.FontWeight.BOLD)),
                ft.DataColumn(ft.Text("Ancho",      weight=ft.FontWeight.BOLD)),
                ft.DataColumn(ft.Text("Largo",      weight=ft.FontWeight.BOLD)),
                ft.DataColumn(ft.Text("Tipo Mant.", weight=ft.FontWeight.BOLD)),
                ft.DataColumn(ft.Text("Frecuencia", weight=ft.FontWeight.BOLD)),
                ft.DataColumn(ft.Text("Refac. Críticas", weight=ft.FontWeight.BOLD)),
                ft.DataColumn(ft.Text("Refacciones",weight=ft.FontWeight.BOLD)),
                ft.DataColumn(ft.Text("Insumos",    weight=ft.FontWeight.BOLD)),
                ft.DataColumn(ft.Text("Prov. Mant.",weight=ft.FontWeight.BOLD)),
                ft.DataColumn(ft.Text("Prov. Refac.",weight=ft.FontWeight.BOLD)),
                ft.DataColumn(ft.Text("Prov. Insumos",weight=ft.FontWeight.BOLD)),
                ft.DataColumn(ft.Text("Herramienta",weight=ft.FontWeight.BOLD)),
                ft.DataColumn(ft.Text("EPP",        weight=ft.FontWeight.BOLD)),
                ft.DataColumn(ft.Text("Observaciones",weight=ft.FontWeight.BOLD)),
                ft.DataColumn(ft.Text("F. Elaboración",weight=ft.FontWeight.BOLD)),
                ft.DataColumn(ft.Text("F. Revisión",weight=ft.FontWeight.BOLD)),
            ],
            rows=[],
            heading_row_color="surface_variant",
        )


        def cargar_tabla():

            tabla_fichas.rows.clear()

            datos = obtener_fichas_con_equipo()

            def _txt(val):
                return ft.Text(str(val or ""))

            for ficha in datos:

                tabla_fichas.rows.append(
                    ft.DataRow(
                        cells=[
                            ft.DataCell(
                                ft.ElevatedButton(
                                    "Ver",
                                    on_click=lambda e, fid=ficha["id_ficha"]: seleccionar_ficha(fid)
                                )
                            ),
                            ft.DataCell(_txt(ficha.get("id_ficha"))),
                            ft.DataCell(_txt(ficha.get("no_ficha"))),
                            ft.DataCell(_txt(ficha.get("codigo_inventario"))),
                            ft.DataCell(_txt(ficha.get("nombre"))),
                            ft.DataCell(_txt(ficha.get("tipo_equipo"))),
                            ft.DataCell(_txt(ficha.get("marca"))),
                            ft.DataCell(_txt(ficha.get("modelo"))),
                            ft.DataCell(_txt(ficha.get("no_serie"))),
                            ft.DataCell(_txt(ficha.get("fabricante"))),
                            ft.DataCell(_txt(ficha.get("ubicacion"))),
                            ft.DataCell(_txt(ficha.get("fecha_compra"))),
                            ft.DataCell(_txt(ficha.get("fecha_instalacion"))),
                            ft.DataCell(_txt(ficha.get("garantia"))),
                            ft.DataCell(_txt(ficha.get("funcion"))),
                            ft.DataCell(_txt(ficha.get("caracteristicas_tec"))),
                            ft.DataCell(_txt(ficha.get("descripcion"))),
                            ft.DataCell(_txt(ficha.get("peso"))),
                            ft.DataCell(_txt(ficha.get("altura"))),
                            ft.DataCell(_txt(ficha.get("ancho"))),
                            ft.DataCell(_txt(ficha.get("largo"))),
                            ft.DataCell(_txt(ficha.get("tipo_mant"))),
                            ft.DataCell(_txt(ficha.get("frecuencia"))),
                            ft.DataCell(_txt(ficha.get("refacciones_criticas"))),
                            ft.DataCell(_txt(ficha.get("refacciones"))),
                            ft.DataCell(_txt(ficha.get("insumos"))),
                            ft.DataCell(_txt(ficha.get("proveedor_mantenimiento"))),
                            ft.DataCell(_txt(ficha.get("proveedor_refacciones"))),
                            ft.DataCell(_txt(ficha.get("proveedor_insumos"))),
                            ft.DataCell(_txt(ficha.get("herramienta"))),
                            ft.DataCell(_txt(ficha.get("epp"))),
                            ft.DataCell(_txt(ficha.get("observaciones"))),
                            ft.DataCell(_txt(ficha.get("fecha_elaboracion"))),
                            ft.DataCell(_txt(ficha.get("fecha_revision"))),
                        ]
                    )
                )

            page.update()

    

        def cargar_ficha(e):
            id_equipo = e.control.value
            if not id_equipo:
                return

    # 1. Siempre cargar datos del equipo primero
            equipo = obtener_equipo_por_id(id_equipo)
            if equipo:
                txt_codigo.value          = str(equipo.get("codigo_inventario", "") or "")
                txt_nombre.value          = str(equipo.get("nombre_equipo", "") or "")
                txt_tipo_equipo.value     = str(equipo.get("tipo_equipo", "") or "")
                txt_marca.value           = str(equipo.get("marca", "") or "")
                txt_modelo.value          = str(equipo.get("modelo", "") or "")
                txt_serie.value           = str(equipo.get("no_serie", "") or "")
                txt_ubicacion.value       = str(equipo.get("ubicacion", "") or "")
                txt_fecha_compra.value    = str(equipo.get("fecha_compra", "") or "")
                txt_fecha_instalacion.value = str(equipo.get("fecha_instalacion", "") or "")
                txt_garantia.value        = str(equipo.get("garantia_hasta", "") or "")

    # 2. Si ya existe una ficha para ese equipo, cargar también sus datos
            ficha = obtener_ficha_por_equipo(id_equipo)
            if ficha:
                ficha_seleccionada["id"] = ficha.get("id_ficha")

                txt_no_ficha.value        = str(ficha.get("no_ficha", "") or "")
                txt_fabricante.value      = str(ficha.get("fabricante", "") or "")

                txt_fecha_elaboracion.value = str(ficha.get("fecha_elaboracion", "") or "")
                txt_fecha_revision.value    = str(ficha.get("fecha_revision", "") or "")

                txt_funcion.value         = str(ficha.get("funcion", "") or "")
                txt_caracteristicas.value = str(ficha.get("caracteristicas_tec", "") or "")  # ← corregido
                txt_descripcion.value     = str(ficha.get("descripcion", "") or "")

                txt_peso.value            = str(ficha.get("peso", "") or "")
                txt_altura.value          = str(ficha.get("altura", "") or "")
                txt_ancho.value           = str(ficha.get("ancho", "") or "")
                txt_largo.value           = str(ficha.get("largo", "") or "")

                txt_tipo_mant.value       = str(ficha.get("tipo_mant", "") or "")
                txt_frecuencia.value      = str(ficha.get("frecuencia", "") or "")

                txt_refacciones_criticas.value = str(ficha.get("refacciones_criticas", "") or "")
                txt_refacciones.value     = str(ficha.get("refacciones", "") or "")
                txt_insumos.value         = str(ficha.get("insumos", "") or "")

                txt_proveedor_mantenimiento.value  = str(ficha.get("proveedor_mantenimiento", "") or "")
                txt_proveedor_refacciones.value    = str(ficha.get("proveedor_refacciones", "") or "")
                txt_proveedor_insumos.value        = str(ficha.get("proveedor_insumos", "") or "")

                txt_herramienta.value     = str(ficha.get("herramienta", "") or "")
                txt_epp.value             = str(ficha.get("epp", "") or "")
                txt_observaciones.value   = str(ficha.get("observaciones", "") or "")

                page.update()

        # =========================
        # DROPDOWN EQUIPOS
        # =========================

        combo_equipo = ft.Dropdown(
            label="Equipo",
            expand=True,
            on_select=cargar_ficha,  # ✔ LO QUE QUIERES
            options=[
                ft.dropdown.Option(
                    key=str(e["id_equipo"]),
                    text=f'{e["codigo_inventario"]} - {e["nombre_equipo"]}'
                )
                for e in equipos
            ]
        )

        # ==========================
        # BOTONES
        # ==========================

        btn_limpiar = ft.ElevatedButton(
            "Limpiar",
            on_click=lambda e: limpiar_formulario()
        )

        btn_agregar = ft.ElevatedButton(
            "Agregar",
            on_click=agregar
        )

        btn_modificar = ft.ElevatedButton(
            "Modificar",
            on_click=modificar
        )

        btn_eliminar = ft.ElevatedButton(
            "Eliminar",
            on_click=eliminar
        )
        # =========================
        # VISTA
        # =========================
        cargar_tabla()
        
        return ft.Row(
        [
            menu_lateral(page, navegar_a),

            ft.VerticalDivider(width=1),

            ft.Container(
                expand=True,
                padding=20,

                content=ft.Column(

                    scroll=ft.ScrollMode.AUTO,

                    controls=[

                        ft.Text(
                            "Gestión de Fichas Técnicas",
                            size=30,
                            weight=ft.FontWeight.BOLD
                        ),

                        # ==========================
                        # FORMULARIO
                        # ==========================

                        ft.Container(

                            padding=20,
                            border_radius=10,

                            content=ft.Column(

                                controls=[

                                    ft.Text(
                                        "Registro de Ficha Técnica",
                                        size=20,
                                        weight=ft.FontWeight.BOLD
                                    ),

                                    combo_equipo,

                                    ft.Row(
                                        [
                                            txt_no_ficha,
                                            txt_codigo,
                                            txt_nombre
                                        ]
                                    ),

                                    ft.Row(
                                        [
                                            txt_tipo_equipo,
                                            txt_marca,
                                            txt_modelo
                                        ]
                                    ),

                                    ft.Row(
                                        [
                                            txt_serie,
                                            txt_fabricante,
                                            txt_ubicacion
                                        ]
                                    ),

                                    ft.Row(
                                        [
                                            txt_fecha_compra,
                                            txt_fecha_instalacion,
                                            txt_garantia
                                        ]
                                    ),

                                    txt_funcion,

                                    txt_caracteristicas,

                                    txt_descripcion,

                                    ft.Row(
                                        [
                                            txt_peso,
                                            txt_altura,
                                            txt_ancho,
                                            txt_largo
                                        ]
                                    ),

                                    ft.Row(
                                        [
                                            txt_tipo_mant,
                                            txt_frecuencia
                                        ]
                                    ),

                                    txt_refacciones_criticas,

                                    txt_refacciones,

                                    txt_insumos,

                                    ft.Row(
                                        [
                                            txt_proveedor_mantenimiento,
                                            txt_proveedor_refacciones,
                                            txt_proveedor_insumos
                                        ]
                                    ),

                                    txt_herramienta,

                                    txt_epp,

                                    txt_observaciones,

                                    ft.Row(
                                        [
                                            txt_fecha_elaboracion,
                                            txt_fecha_revision
                                        ]
                                    ),

                                    ft.Row(
                                        [
                                            btn_limpiar,
                                            btn_agregar,
                                            btn_modificar,
                                            btn_eliminar
                                        ],
                                        alignment=ft.MainAxisAlignment.END
                                    )

                                ]
                            )
                        ),

                        ft.Divider(),

                        ft.Text(
                            "Lista de Fichas Técnicas",
                            size=20,
                            weight=ft.FontWeight.BOLD
                        ),

                        ft.Container(
                            border=ft.Border.all(1, "black12"),
                            border_radius=6,
                            bgcolor="white",
                            padding=10,
                            content=ft.Row(
                                [tabla_fichas],
                                scroll=ft.ScrollMode.AUTO,
                                vertical_alignment=ft.CrossAxisAlignment.START,
                            )
                        )

                    ]
                )
            )
        ],
        expand=True
    )