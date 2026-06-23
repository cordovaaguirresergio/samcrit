# views/login.py

import flet as ft
from database.connection import validar_usuario


def login_view(page: ft.Page, navegar_funtion):

    img_logo = ft.Image(
        src="logo.png",
        width=300,
        height=300,
        fit="contain",
    )

    txt_email = ft.TextField(
        label="Correo Electrónico",
        hint_text="ejemplo@correo.com",
        icon="email",
        width=420,
        height=55,
        border_color="#6F3BA8",
        focused_border_color="#6F3BA8",
    )

    txt_password = ft.TextField(
        label="Contraseña",
        password=True,
        can_reveal_password=True,
        icon="lock",
        width=420,
        height=55,
        border_color="#6F3BA8",
        focused_border_color="#6F3BA8",
        on_submit=lambda e: btn_ingresar_click(e)
    )

    lbl_error = ft.Text(
        value="",
        color="red",
        weight="bold",
    )

    def btn_ingresar_click(e):

        lbl_error.value = ""

        if not txt_email.value or not txt_password.value:
            lbl_error.value = "Por favor llena todos los campos."
            page.update()
            return

        try:

            usuario = validar_usuario(
                txt_email.value,
                txt_password.value
            )

            if usuario:

                page.usuario_id = usuario["id_tecnico"]
                page.usuario_nombre = usuario["nombre_completo"]
                page.usuario_rol = usuario["rol"]

                navegar_funtion("/dashboard")

            else:

                lbl_error.value = "Correo o contraseña incorrectos."
                page.update()

        except Exception as ex:

            lbl_error.value = f"Error: {str(ex)}"
            page.update()

    boton_login = ft.Container(
        width=420,
        height=55,
        content=ft.ElevatedButton(
            width=420,
            height=55,
            bgcolor="#532A7B",
            color="white",
            on_click=btn_ingresar_click,
            content=ft.Text(
                "Iniciar sesión",
                size=16,
                weight="bold",
                color="white"
            )
        )
    )

    return ft.Container(
        width=560,
        bgcolor="white",
        border_radius=20,
        padding=40,
        content=ft.Column(
            controls=[
                img_logo,

                ft.Text(
                    "Inicia sesión para continuar",
                    size=14,
                    color="grey",
                ),

                ft.Container(height=10),

                txt_email,

                txt_password,

                lbl_error,

                ft.Container(height=10),

                boton_login,
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=15,
        ),
    )