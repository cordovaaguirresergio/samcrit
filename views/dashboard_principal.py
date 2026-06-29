# views/dashboard_principal.py

import flet as ft
from views.layout import menu_lateral
from database.connection import obtener_datos_dashboard


def dashboard_principal(page, navegar):

    # ==========================
    # OBTENER DATOS REALES
    # ==========================
    try:
        datos = obtener_datos_dashboard()
    except Exception as e:
        print(f"Error dashboard: {e}")
        datos = {}

    equipos_activos      = datos.get("equipos_activos", 0)
    solicitudes_abiertas = datos.get("solicitudes_abiertas", 0)
    planes_pendientes    = datos.get("planes_pendientes", 0)
    ots_recientes_lista  = datos.get("ots_recientes", [])

    programados   = datos.get("programados", 0)
    ejecutados    = datos.get("ejecutados", 0)
    no_ejecutados = datos.get("no_ejecutados", 0)
    reprogramados = datos.get("reprogramados", 0)

    operativos    = datos.get("operativos", 0)
    no_operativos = datos.get("no_operativos", 0)

    tipo_preventivo = datos.get("tipo_preventivo", 0)
    tipo_correctivo = datos.get("tipo_correctivo", 0)
    tipo_inspeccion = datos.get("tipo_inspeccion", 0)

    cumplimiento = (ejecutados / programados) if programados > 0 else 0
    efectividad  = (ejecutados / (ejecutados + no_ejecutados)) if (ejecutados + no_ejecutados) > 0 else 0

    # ==========================
    # TARJETA
    # ==========================
    def tarjeta(titulo, valor, color):
        return ft.Container(
            bgcolor="white",
            border_radius=14,
            padding=18,
            expand=True,
            content=ft.Column(
                spacing=6,
                controls=[
                    ft.Text(titulo, color="#888", size=13),
                    ft.Text(str(valor), size=30,
                            weight=ft.FontWeight.BOLD, color=color),
                ]
            )
        )

    # ==========================
    # DONA con contenedores
    # ==========================
    def segmento_dona(label, valor, total, color):
        pct = (valor / total * 100) if total > 0 else 0
        return ft.Row(
            spacing=8,
            controls=[
                ft.Container(width=14, height=14, bgcolor=color,
                             border_radius=3),
                ft.Text(f"{label}", size=12, expand=True),
                ft.Text(f"{pct:.0f}%  ({valor})", size=12,
                        weight=ft.FontWeight.W_600, color=color),
            ]
        )

    total_tipo = tipo_preventivo + tipo_correctivo + tipo_inspeccion
    if total_tipo == 0:
        total_tipo = 1

    # Barras proporcionales para la dona visual
    def barra_dona(valor, total, color):
        w = max(int((valor / total) * 260), 4) if total > 0 else 4
        return ft.Container(width=w, height=28, bgcolor=color)

    grafica_tipo = ft.Container(
        bgcolor="white",
        border_radius=14,
        padding=18,
        expand=True,
        content=ft.Column(
            spacing=10,
            controls=[
                ft.Text("Mantenimientos por Tipo",
                        weight=ft.FontWeight.BOLD, size=14),
                ft.Row(
                    spacing=2,
                    controls=[
                        barra_dona(tipo_preventivo, total_tipo, "#6A1B9A"),
                        barra_dona(tipo_correctivo, total_tipo, "#EC4899"),
                        barra_dona(tipo_inspeccion, total_tipo, "#22C55E"),
                    ]
                ),
                ft.Container(height=4),
                segmento_dona("Preventivo",  tipo_preventivo, total_tipo, "#6A1B9A"),
                segmento_dona("Correctivo",  tipo_correctivo, total_tipo, "#EC4899"),
                segmento_dona("Inspección",  tipo_inspeccion, total_tipo, "#22C55E"),
                ft.Container(height=2),
                ft.Text(f"Total: {total_tipo} registros",
                        size=11, color="#aaa"),
            ]
        )
    )

    # ==========================
    # BARRAS — Equipos por estado
    # ==========================
    total_eq = max(operativos + no_operativos, 1)

    def barra_eq(valor, total, color, label):
        w = max(int((valor / total) * 220), 6) if total > 0 else 6
        return ft.Column(
            spacing=4,
            controls=[
                ft.Row(
                    spacing=8,
                    controls=[
                        ft.Text(label, size=12, width=100),
                        ft.Container(
                            width=w, height=22,
                            bgcolor=color,
                            border_radius=4
                        ),
                        ft.Text(str(valor), size=12,
                                weight=ft.FontWeight.BOLD, color=color),
                    ]
                )
            ]
        )

    grafica_equipos = ft.Container(
        bgcolor="white",
        border_radius=14,
        padding=18,
        expand=True,
        content=ft.Column(
            spacing=10,
            controls=[
                ft.Text("Equipos por Estado",
                        weight=ft.FontWeight.BOLD, size=14),
                ft.Container(height=8),
                barra_eq(operativos,    total_eq, "#22C55E", "Operativos"),
                barra_eq(no_operativos, total_eq, "#EC4899", "No Operativos"),
                ft.Container(height=4),
                ft.Text(f"Total equipos: {operativos + no_operativos}",
                        size=11, color="#aaa"),
            ]
        )
    )

    # ==========================
    # BARRA DE PROGRESO — Indicador
    # ==========================
    def barra_progreso(label, valor, meta, color_ok, color_mal):
        pct_val  = min(valor * 100, 100)
        color    = color_ok if valor >= meta else color_mal
        pct_meta = min(meta * 100, 100)
        ancho_barra = max(int(pct_val * 3.2), 4)
        ancho_meta  = max(int(pct_meta * 3.2), 2)

        return ft.Column(
            spacing=6,
            controls=[
                ft.Row(
                    controls=[
                        ft.Text(label, size=13,
                                weight=ft.FontWeight.W_600, expand=True),
                        ft.Text(f"{pct_val:.1f}%",
                                weight=ft.FontWeight.BOLD,
                                color=color, size=14),
                        ft.Text(f"  meta {pct_meta:.0f}%",
                                color="#aaa", size=11),
                    ]
                ),
                ft.Stack(
                    width=320,
                    height=20,
                    controls=[
                        ft.Container(
                            width=320, height=20,
                            bgcolor="#F0F0F0",
                            border_radius=10
                        ),
                        ft.Container(
                            width=ancho_barra,
                            height=20,
                            bgcolor=color,
                            border_radius=10
                        ),
                        ft.Container(
                            left=max(ancho_meta - 2, 0),
                            width=4, height=20,
                            bgcolor="#555",
                            border_radius=2
                        ),
                    ]
                ),
            ]
        )

    grafica_indicadores = ft.Container(
        bgcolor="white",
        border_radius=14,
        padding=18,
        content=ft.Column(
            spacing=10,
            controls=[
                ft.Text("Cumplimiento y Efectividad (según planes)",
                        weight=ft.FontWeight.BOLD, size=14),
                ft.Text(
                    "La línea vertical marca la meta. Verde = alcanzada, Rojo = por debajo.",
                    color="#999", size=11
                ),
                ft.Container(height=4),
                ft.Row(
                    spacing=20,
                    controls=[
                        ft.Column(spacing=2, controls=[
                            ft.Text("Programados", size=11, color="#666"),
                            ft.Text(str(programados), size=22,
                                    weight=ft.FontWeight.BOLD, color="#6A1B9A"),
                        ]),
                        ft.Column(spacing=2, controls=[
                            ft.Text("Ejecutados", size=11, color="#666"),
                            ft.Text(str(ejecutados), size=22,
                                    weight=ft.FontWeight.BOLD, color="#22C55E"),
                        ]),
                        ft.Column(spacing=2, controls=[
                            ft.Text("No Ejecutados", size=11, color="#666"),
                            ft.Text(str(no_ejecutados), size=22,
                                    weight=ft.FontWeight.BOLD, color="#EC4899"),
                        ]),
                        ft.Column(spacing=2, controls=[
                            ft.Text("Reprogramados", size=11, color="#666"),
                            ft.Text(str(reprogramados), size=22,
                                    weight=ft.FontWeight.BOLD, color="#F59E0B"),
                        ]),
                    ]
                ),
                ft.Container(height=6),
                barra_progreso("Cumplimiento", cumplimiento, 0.75,
                               "#22C55E", "#EC4899"),
                ft.Container(height=6),
                barra_progreso("Efectividad",  efectividad,  0.60,
                               "#22C55E", "#F59E0B"),
            ]
        )
    )

    # ==========================
    # TABLA OTs RECIENTES
    # ==========================
    filas_ots = []
    for ot in ots_recientes_lista[:6]:
        color_estado = {
            "Funcionando":               "#22C55E",
            "Funcionando Parcial":       "#F59E0B",
            "Fuera de Servicio":         "#EC4899",
            "Requiere Correctivo Extra": "#F59E0B",
        }.get(str(ot.get("estado_final", "")), "#666")

        filas_ots.append(
            ft.DataRow(cells=[
                ft.DataCell(ft.Text(str(ot.get("id_ot", "")), size=12)),
                ft.DataCell(ft.Text(str(ot.get("tecnico_ot", "")), size=12)),
                ft.DataCell(ft.Text(str(ot.get("fecha_inicio", "")), size=12)),
                ft.DataCell(ft.Text(
                    str(ot.get("estado_final", "")),
                    size=12, color=color_estado
                )),
            ])
        )

    if not filas_ots:
        filas_ots.append(ft.DataRow(cells=[
            ft.DataCell(ft.Text("Sin OTs registradas", color="#aaa", size=12)),
            ft.DataCell(ft.Text("")),
            ft.DataCell(ft.Text("")),
            ft.DataCell(ft.Text("")),
        ]))

    tabla_ots = ft.Container(
        bgcolor="white",
        border_radius=14,
        padding=18,
        expand=True,
        content=ft.Column(
            spacing=10,
            controls=[
                ft.Text("OT's Recientes",
                        weight=ft.FontWeight.BOLD, size=14),
                ft.Row(
                    scroll=ft.ScrollMode.AUTO,
                    controls=[
                        ft.DataTable(
                            heading_row_color="#F7F7FA",
                            columns=[
                                ft.DataColumn(ft.Text("ID", size=12, weight=ft.FontWeight.BOLD)),
                                ft.DataColumn(ft.Text("Técnico", size=12, weight=ft.FontWeight.BOLD)),
                                ft.DataColumn(ft.Text("Fecha inicio", size=12, weight=ft.FontWeight.BOLD)),
                                ft.DataColumn(ft.Text("Estado final", size=12, weight=ft.FontWeight.BOLD)),
                            ],
                            rows=filas_ots
                        )
                    ]
                )
            ]
        )
    )

    # ==========================
    # LAYOUT COMPLETO
    # ==========================
    contenido = ft.Container(
        expand=True,
        bgcolor="#F7F7FA",
        padding=25,
        content=ft.Column(
            scroll=ft.ScrollMode.AUTO,
            spacing=14,
            controls=[
                ft.Text(
                    f"¡Bienvenido, {getattr(page, 'usuario_nombre', 'Usuario')}!",
                    size=28,
                    weight=ft.FontWeight.BOLD
                ),
                ft.Text("Resumen del estado del sistema.",
                        color="#888", size=13),

                ft.Row(
                    spacing=12,
                    controls=[
                        tarjeta("Equipos Activos",      equipos_activos,      "#F59E0B"),
                        tarjeta("Solicitudes Abiertas", solicitudes_abiertas, "#EC4899"),
                        tarjeta("Planes Pendientes",    planes_pendientes,    "#7C3AED"),
                        tarjeta("OTs Registradas",      len(ots_recientes_lista), "#22C55E"),
                    ]
                ),

                ft.Row(
                    spacing=12,
                    controls=[grafica_tipo, grafica_equipos]
                ),

                grafica_indicadores,

                tabla_ots,
            ]
        )
    )

    return ft.Row(
        [menu_lateral(page, navegar), contenido],
        expand=True
    )