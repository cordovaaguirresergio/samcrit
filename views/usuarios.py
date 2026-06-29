import flet as ft

from database.connection import (
    obtener_usuarios,
    agregar_usuario,
    actualizar_usuario,
    eliminar_usuario
)

from views.layout import menu_lateral



def usuarios_view(page: ft.Page, navegar_a):

    id_seleccionado = None

    txt_nombre = ft.TextField(
        label="Nombre completo",
        width=350
    )   

    txt_email = ft.TextField(
        label="Correo",
        width=350
    )

    txt_password = ft.TextField(
        label="Contraseña",
        password=True,
        can_reveal_password=True,
        width=350
    )

    dd_rol = ft.Dropdown(
        label="Rol",
        width=350,
        options=[
            ft.dropdown.Option("Administrador"),
            ft.dropdown.Option("Supervisor"),
            ft.dropdown.Option("Técnico")
        ]
    )

    sw_activo = ft.Switch(
        label="Usuario Activo",
        value=True
    )

    tabla = ft.DataTable(
        expand=True,
        columns=[
        ft.DataColumn(ft.Text("Acción")),
        ft.DataColumn(ft.Text("ID")),
        ft.DataColumn(ft.Text("Nombre")),
        ft.DataColumn(ft.Text("Correo")),
        ft.DataColumn(ft.Text("Rol")),
        ft.DataColumn(ft.Text("Fecha Registro")),
        ft.DataColumn(ft.Text("Activo"))
        ],
        rows=[]
    )

    def limpiar():

        nonlocal id_seleccionado

        id_seleccionado = None

        txt_nombre.value = ""
        txt_email.value = ""
        txt_password.value = ""
        dd_rol.value = None
        sw_activo.value = True

        page.update()

    def cargar_datos():

        tabla.rows.clear()

        usuarios = obtener_usuarios()

        for usuario in usuarios:

            tabla.rows.append(
                ft.DataRow(
    cells=[

        ft.DataCell(
            ft.ElevatedButton(
                "Seleccionar",
                icon=ft.Icons.EDIT,
                on_click=lambda e, u=usuario: seleccionar_usuario(u)
            )
        ),

        ft.DataCell(
            ft.Text(str(usuario["id_tecnico"]))
        ),

        ft.DataCell(
            ft.Text(usuario["nombre_completo"])
        ),

        ft.DataCell(
            ft.Text(usuario["email"])
        ),

        ft.DataCell(
            ft.Text(usuario["rol"])
        ),

        ft.DataCell(
            ft.Text(str(usuario["fecha_registro"]))
        ),

        ft.DataCell(
            ft.Text(
                "Sí" if usuario["activo"] else "No"
            )
        )
    ]
)
            )

        page.update()

    def seleccionar_usuario(usuario):

        nonlocal id_seleccionado

        id_seleccionado = usuario["id_tecnico"]

        txt_nombre.value = usuario["nombre_completo"]
        txt_email.value = usuario["email"]
        txt_password.value = usuario.get("password", "")
        dd_rol.value = usuario["rol"]
        sw_activo.value = bool(usuario["activo"])

        page.update()


    
    def guardar_usuario(e):

        if (
            not txt_nombre.value
            or not txt_email.value
            or not txt_password.value
            or not dd_rol.value
        ):
            page.snack_bar = ft.SnackBar(
                ft.Text("Complete todos los campos")
            )

            page.snack_bar.open = True
            page.update()
            return

        datos = (
            txt_nombre.value,
            txt_email.value,
            txt_password.value,
            dd_rol.value,
            1 if sw_activo.value else 0
        )

        if id_seleccionado is None:

            ok = agregar_usuario(datos)

            mensaje = "Usuario agregado"

        else:

            ok = actualizar_usuario(
                id_seleccionado,
                datos
            )

            mensaje = "Usuario actualizado"

        if ok:

            page.snack_bar = ft.SnackBar(
                ft.Text(mensaje)
            )

        page.snack_bar.open = True

        limpiar()

        cargar_datos()

    page.update()

    def borrar_usuario(e):

        nonlocal id_seleccionado

        if id_seleccionado is None:
            return

        if eliminar_usuario(id_seleccionado):

            page.snack_bar = ft.SnackBar(
                ft.Text("Usuario eliminado")
            )

            page.snack_bar.open = True

            limpiar()

            cargar_datos()

        page.update()

    cargar_datos()

    contenido = ft.Container(
        expand=True,
        padding=20,
        content=ft.Column(
            expand=True,
            controls=[

                ft.Text(
                    "Administración de Usuarios",
                    size=26,
                    weight=ft.FontWeight.BOLD
                ),

                ft.Card(
                    content=ft.Container(
                        padding=20,
                        content=ft.Column(
                            controls=[

                                ft.ResponsiveRow([
                                    ft.Container(
                                        col={"md": 6},
                                        content=txt_nombre
                                    ),
                                    ft.Container(
                                        col={"md": 6},
                                        content=txt_email
                                    )
                                ]),

                                ft.ResponsiveRow([
                                    ft.Container(
                                        col={"md": 6},
                                        content=txt_password
                                    ),
                                    ft.Container(
                                        col={"md": 6},
                                        content=dd_rol
                                    )
                                ]),

                                sw_activo,

                                ft.Row(
                                    controls=[

                                        ft.ElevatedButton(
                                            "Guardar",

                                            on_click=guardar_usuario
                                        ),

                                        ft.ElevatedButton(
                                            "Eliminar",

                                            on_click=borrar_usuario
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
                        controls=[tabla]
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