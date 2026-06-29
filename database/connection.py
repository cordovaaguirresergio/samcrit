import mysql.connector
from mysql.connector import Error


def get_connection():
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="crit_mantenimiento",
            port=3306
        )

        if connection.is_connected():
            return connection

    except Error as e:
        print(f"Error al conectar a la base de datos: {e}")
        return None


# ==================================================
# USUARIOS
# ==================================================
def agregar_usuario(datos):

    db = get_connection()

    if db is None:
        return False

    try:

        cursor = db.cursor()

        query = """
        INSERT INTO usuarios
        (
            nombre_completo,
            email,
            password,
            rol,
            fecha_registro,
            activo
        )
        VALUES
        (
            %s,
            %s,
            %s,
            %s,
            NOW(),
            %s
        )
        """

        cursor.execute(query, datos)

        db.commit()

        cursor.close()

        return True

    except Error as e:

        print(f"Error al agregar usuario: {e}")
        return False

    finally:

        if db and db.is_connected():
            db.close()

def actualizar_usuario(id_tecnico, datos):

    db = get_connection()

    if db is None:
        return False

    try:

        cursor = db.cursor()

        query = """
        UPDATE usuarios
        SET
            nombre_completo=%s,
            email=%s,
            password=%s,
            rol=%s,
            activo=%s
        WHERE id_tecnico=%s
        """

        cursor.execute(
            query,
            (
                *datos,
                id_tecnico
            )
        )

        db.commit()

        cursor.close()

        return True

    except Error as e:

        print(f"Error al actualizar usuario: {e}")
        return False

    finally:

        if db and db.is_connected():
            db.close()


def eliminar_usuario(id_tecnico):

    db = get_connection()

    if db is None:
        return False

    try:

        cursor = db.cursor()

        cursor.execute(
            """
            DELETE FROM usuarios
            WHERE id_tecnico = %s
            """,
            (id_tecnico,)
        )

        db.commit()

        cursor.close()

        return True

    except Error as e:

        print(f"Error al eliminar usuario: {e}")
        return False

    finally:

        if db and db.is_connected():
            db.close()
            
def obtener_usuarios():

    db = get_connection()

    if db is None:
        return []

    resultado = []

    try:
        cursor = db.cursor(dictionary=True)

        cursor.execute("SELECT * FROM usuarios")

        resultado = cursor.fetchall()

        cursor.close()

    except Error as e:
        print(f"Error al ejecutar la consulta de usuarios: {e}")

    finally:
        if db and db.is_connected():
            db.close()

    return resultado


def validar_usuario(email, password):

    db = get_connection()

    if db is None:
        return None

    usuario = None

    try:
        cursor = db.cursor(dictionary=True)

        query = """
        SELECT
            id_tecnico,
            nombre_completo,
            email,
            rol
        FROM usuarios
        WHERE email = %s
        AND password = %s
        AND activo = 1
        """

        cursor.execute(query, (email, password))

        usuario = cursor.fetchone()

        cursor.close()

    except Error as e:
        print(f"Error al validar usuario: {e}")

    finally:
        if db and db.is_connected():
            db.close()

    return usuario


# ==================================================
# EQUIPOS
# ==================================================

def obtener_equipos():

    db = get_connection()

    if db is None:
        return []

    resultado = []

    try:
        cursor = db.cursor(dictionary=True)

        query = """
        SELECT *
        FROM equipos
        ORDER BY id_equipo DESC
        """

        cursor.execute(query)

        resultado = cursor.fetchall()

        cursor.close()

    except Error as e:
        print(f"Error al obtener equipos: {e}")

    finally:
        if db and db.is_connected():
            db.close()

    return resultado

def obtener_equipos_dropdown():

    db = get_connection()

    if db is None:
        return []

    try:

        cursor = db.cursor(dictionary=True)

        cursor.execute("""
            SELECT
                id_equipo,
                codigo_inventario,
                nombre_equipo
            FROM equipos
            ORDER BY nombre_equipo
        """)

        datos = cursor.fetchall()

        cursor.close()

        return datos

    except Error as e:

        print(f"Error al obtener equipos: {e}")
        return []

    finally:

        if db and db.is_connected():
            db.close()

def agregar_equipo(datos):

    db = get_connection()

    if db is None:
        return False

    try:

        cursor = db.cursor()

        query = """
        INSERT INTO equipos
        (
            codigo_inventario,
            nombre_equipo,
            ubicacion,
            tipo_equipo,
            marca,
            modelo,
            no_serie,
            criticidad,
            estado_actual,
            fecha_compra,
            fecha_instalacion,
            garantia_hasta,
            estado
        )
        VALUES
        (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
        """

        cursor.execute(query, datos)

        db.commit()

        cursor.close()

        return True

    except Error as e:

        print(f"Error al agregar equipo: {e}")
        return False

    finally:

        if db and db.is_connected():
            db.close()


def actualizar_equipo(id_equipo, datos):

    db = get_connection()

    if db is None:
        return False

    try:

        cursor = db.cursor()

        query = """
        UPDATE equipos
        SET
            codigo_inventario=%s,
            nombre_equipo=%s,
            ubicacion=%s,
            tipo_equipo=%s,
            marca=%s,
            modelo=%s,
            no_serie=%s,
            criticidad=%s,
            estado_actual=%s,
            fecha_compra=%s,
            fecha_instalacion=%s,
            garantia_hasta=%s,
            estado=%s
        WHERE id_equipo=%s
        """

        cursor.execute(
            query,
            (
                *datos,
                id_equipo
            )
        )

        db.commit()

        cursor.close()

        return True

    except Error as e:

        print(f"Error al actualizar equipo: {e}")
        return False

    finally:

        if db and db.is_connected():
            db.close()


def eliminar_equipo(id_equipo):

    db = get_connection()

    if db is None:
        return False

    try:

        cursor = db.cursor()

        cursor.execute(
            "DELETE FROM equipos WHERE id_equipo = %s",
            (id_equipo,)
        )

        db.commit()

        cursor.close()

        return True

    except Error as e:

        print(f"Error al eliminar equipo: {e}")
        return False

    finally:

        if db and db.is_connected():
            db.close()


# ==================================================
# FICHAS TECNICAS
# ==================================================

def obtener_fichas_tecnicas():

    db = get_connection()

    if db is None:
        return []

    try:

        cursor = db.cursor(dictionary=True)

        cursor.execute("""
            SELECT *
            FROM fichas_tecnicas
            ORDER BY id_ficha DESC
        """)

        datos = cursor.fetchall()

        cursor.close()

        return datos

    except Error as e:

        print(f"Error al obtener fichas técnicas: {e}")
        return []

    finally:

        if db and db.is_connected():
            db.close()


def obtener_ficha_tecnica(id_ficha):

    db = get_connection()

    if db is None:
        return None

    try:

        cursor = db.cursor(dictionary=True)

        cursor.execute("""
            SELECT *
            FROM fichas_tecnicas
            WHERE id_ficha = %s
        """, (id_ficha,))

        dato = cursor.fetchone()

        cursor.close()

        return dato

    except Error as e:

        print(f"Error al obtener ficha técnica: {e}")
        return None

    finally:

        if db and db.is_connected():
            db.close()

def obtener_ficha_por_equipo(id_equipo):

    db = get_connection()

    if db is None:
        return None

    try:

        cursor = db.cursor(dictionary=True)

        cursor.execute("""
            SELECT *
            FROM fichas_tecnicas
            WHERE id_equipo = %s
            LIMIT 1
        """, (id_equipo,))

        ficha = cursor.fetchone()

        cursor.close()

        return ficha

    except Error as e:

        print(f"Error al obtener ficha por equipo: {e}")
        return None

    finally:

        if db and db.is_connected():
            db.close()

def obtener_fichas_con_equipo():

    db = get_connection()

    if db is None:
        return []

    try:

        cursor = db.cursor(dictionary=True)

        cursor.execute("""
            SELECT
                f.*
            FROM fichas_tecnicas f
            ORDER BY f.id_ficha DESC
        """)

        datos = cursor.fetchall()

        cursor.close()

        return datos

    except Error as e:

        print(f"Error al obtener fichas: {e}")
        return []

    finally:

        if db and db.is_connected():
            db.close()

def obtener_equipo_por_id(id_equipo):

    db = get_connection()

    if db is None:
        return None

    try:

        cursor = db.cursor(dictionary=True)

        cursor.execute("""
            SELECT *
            FROM equipos
            WHERE id_equipo = %s
        """, (id_equipo,))

        dato = cursor.fetchone()

        cursor.close()

        return dato

    except Error as e:

        print(f"Error al obtener equipo: {e}")
        return None

    finally:

        if db and db.is_connected():
            db.close()

def agregar_ficha_tecnica(datos):

    db = get_connection()

    if db is None:
        return False

    try:

        cursor = db.cursor()

        query = """
        INSERT INTO fichas_tecnicas
        (
            codigo_inventario,
            tipo_equipo,
            no_ficha,
            nombre,
            fecha_elaboracion,
            fecha_revision,
            marca,
            no_serie,
            modelo,
            fabricante,
            funcion,
            ubicacion,
            fecha_compra,
            fecha_instalacion,
            garantia,
            peso,
            altura,
            ancho,
            largo,
            caracteristicas_tec,
            refacciones_criticas,
            insumos,
            proveedor_mantenimiento,
            proveedor_insumos,
            proveedor_refacciones,
            observaciones,
            tipo_mant,
            frecuencia,
            descripcion,
            herramienta,
            epp,
            refacciones,
            id_equipo
        )
        VALUES
        (
            %s,%s,%s,%s,%s,%s,%s,%s,
            %s,%s,%s,%s,%s,%s,%s,%s,
            %s,%s,%s,%s,%s,%s,%s,%s,
            %s,%s,%s,%s,%s,%s,%s,%s,
            %s
        )
        """

        print("TOTAL DATOS:", len(datos))
        
        cursor.execute(query, datos)

        db.commit()

        cursor.close()

        return True

    except Error as e:

        print(f"Error al agregar ficha técnica: {e}")
        return False

    finally:

        if db and db.is_connected():
            db.close()


def actualizar_ficha_tecnica(id_ficha, datos):

    db = get_connection()

    if db is None:
        return False

    try:

        cursor = db.cursor()

        query = """
        UPDATE fichas_tecnicas
        SET
            codigo_inventario=%s,
            tipo_equipo=%s,
            no_ficha=%s,
            nombre=%s,
            fecha_elaboracion=%s,
            fecha_revision=%s,
            marca=%s,
            no_serie=%s,
            modelo=%s,
            fabricante=%s,
            funcion=%s,
            ubicacion=%s,
            fecha_compra=%s,
            fecha_instalacion=%s,
            garantia=%s,
            peso=%s,
            altura=%s,
            ancho=%s,
            largo=%s,
            caracteristicas_tec=%s,
            refacciones_criticas=%s,
            insumos=%s,
            proveedor_mantenimiento=%s,
            proveedor_insumos=%s,
            proveedor_refacciones=%s,
            observaciones=%s,
            tipo_mant=%s,
            frecuencia=%s,
            descripcion=%s,
            herramienta=%s,
            epp=%s,
            refacciones=%s,
            id_equipo=%s
        WHERE id_ficha=%s
        """

        cursor.execute(
            query,
            (
                *datos,
                id_ficha
            )
        )

        db.commit()

        cursor.close()

        return True

    except Error as e:

        print(f"Error al actualizar ficha técnica: {e}")
        return False

    finally:

        if db and db.is_connected():
            db.close()


def eliminar_ficha_tecnica(id_ficha):

    db = get_connection()

    if db is None:
        return False

    try:

        cursor = db.cursor()

        cursor.execute(
            """
            DELETE FROM fichas_tecnicas
            WHERE id_ficha = %s
            """,
            (id_ficha,)
        )

        db.commit()

        cursor.close()

        return True

    except Error as e:

        print(f"Error al eliminar ficha técnica: {e}")
        return False

    finally:

        if db and db.is_connected():
            db.close()

# ==================================================
# PROCEDIMIENTOS DE MANTENIMIENTO
# ==================================================

def obtener_procedimientos():

    db = get_connection()

    if db is None:
        return []

    try:
        cursor = db.cursor(dictionary=True)

        cursor.execute("""
            SELECT *
            FROM procedimiento_mantenimiento
            ORDER BY tipo_equipo ASC, id_proce ASC
        """)

        datos = cursor.fetchall()

        cursor.close()

        return datos

    except Error as e:
        print(f"Error al obtener procedimientos: {e}")
        return []

    finally:
        if db and db.is_connected():
            db.close()


def obtener_procedimiento(id_proce):

    db = get_connection()

    if db is None:
        return None

    try:
        cursor = db.cursor(dictionary=True)

        cursor.execute("""
            SELECT *
            FROM procedimiento_mantenimiento
            WHERE id_proce = %s
        """, (id_proce,))

        dato = cursor.fetchone()

        cursor.close()

        return dato

    except Error as e:
        print(f"Error al obtener procedimiento: {e}")
        return None

    finally:
        if db and db.is_connected():
            db.close()


def obtener_procedimientos_dropdown():

    db = get_connection()

    if db is None:
        return []

    try:
        cursor = db.cursor(dictionary=True)

        cursor.execute("""
            SELECT
                id_proce,
                tipo_equipo,
                actividad
            FROM procedimiento_mantenimiento
            ORDER BY tipo_equipo ASC, actividad ASC
        """)

        datos = cursor.fetchall()

        cursor.close()

        return datos

    except Error as e:
        print(f"Error al obtener procedimientos dropdown: {e}")
        return []

    finally:
        if db and db.is_connected():
            db.close()


def agregar_procedimiento(datos):

    db = get_connection()

    if db is None:
        return False

    try:
        cursor = db.cursor()

        query = """
        INSERT INTO procedimiento_mantenimiento
        (
            tipo_equipo,
            actividad,
            tiempo_estandar,
            seguridad_epp,
            seguridad_medidas,
            material_insumos,
            material_repu_refa,
            material_herramienta,
            pasos_procedimiento
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """

        cursor.execute(query, datos)

        db.commit()

        cursor.close()

        return True

    except Error as e:
        print(f"Error al agregar procedimiento: {e}")
        return False

    finally:
        if db and db.is_connected():
            db.close()


def actualizar_procedimiento(id_proce, datos):

    db = get_connection()

    if db is None:
        return False

    try:
        cursor = db.cursor()

        query = """
        UPDATE procedimiento_mantenimiento
        SET
            tipo_equipo          = %s,
            actividad            = %s,
            tiempo_estandar      = %s,
            seguridad_epp        = %s,
            seguridad_medidas    = %s,
            material_insumos     = %s,
            material_repu_refa   = %s,
            material_herramienta = %s,
            pasos_procedimiento  = %s
        WHERE id_proce = %s
        """

        cursor.execute(query, (*datos, id_proce))

        db.commit()

        cursor.close()

        return True

    except Error as e:
        print(f"Error al actualizar procedimiento: {e}")
        return False

    finally:
        if db and db.is_connected():
            db.close()


def eliminar_procedimiento(id_proce):

    db = get_connection()

    if db is None:
        return False

    try:
        cursor = db.cursor()

        cursor.execute("""
            DELETE FROM procedimiento_mantenimiento
            WHERE id_proce = %s
        """, (id_proce,))

        db.commit()

        cursor.close()

        return True

    except Error as e:
        print(f"Error al eliminar procedimiento: {e}")
        return False

    finally:
        if db and db.is_connected():
            db.close()

# ==================================================
# CALENDARIO / PLANES DE MANTENIMIENTO
# ==================================================
# Pega este bloque al final de tu database/connection.py

def obtener_planes():

    db = get_connection()

    if db is None:
        return []

    try:
        cursor = db.cursor(dictionary=True)

        cursor.execute("""
            SELECT *
            FROM programacion
            ORDER BY fecha_sugerida ASC, prioridad DESC
        """)

        datos = cursor.fetchall()

        cursor.close()

        return datos

    except Error as e:
        print(f"Error al obtener planes: {e}")
        return []

    finally:
        if db and db.is_connected():
            db.close()


def agregar_plan(datos):
    """
    datos = (
        id_equipo, id_procedimiento, actividad,
        insumos_necesarios, herramientas, epp,
        frecuencia_dias, fecha_sugerida,
        tipo, tipo_mp, prioridad,
        tiempo_estandar_min, estado_plan
    )
    """

    db = get_connection()

    if db is None:
        return False

    try:
        cursor = db.cursor()

        query = """
        INSERT INTO programacion
        (
            id_equipo,
            id_procedimiento,
            actividad,
            insumos_necesarios,
            herramientas,
            epp,
            frecuencia_dias,
            fecha_sugerida,
            tipo,
            tipo_mp,
            prioridad,
            tiempo_estandar_min,
            estado_plan
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """

        cursor.execute(query, datos)

        db.commit()

        cursor.close()

        return True

    except Error as e:
        print(f"Error al agregar plan: {e}")
        return False

    finally:
        if db and db.is_connected():
            db.close()


def actualizar_plan(id_programacion, datos):

    db = get_connection()

    if db is None:
        return False

    try:
        cursor = db.cursor()

        query = """
        UPDATE programacion
        SET
            id_equipo           = %s,
            id_procedimiento    = %s,
            actividad           = %s,
            insumos_necesarios  = %s,
            herramientas        = %s,
            epp                 = %s,
            frecuencia_dias     = %s,
            fecha_sugerida      = %s,
            tipo                = %s,
            tipo_mp             = %s,
            prioridad           = %s,
            tiempo_estandar_min = %s,
            estado_plan         = %s
        WHERE id_programacion = %s
        """

        cursor.execute(query, (*datos, id_programacion))

        db.commit()

        cursor.close()

        return True

    except Error as e:
        print(f"Error al actualizar plan: {e}")
        return False

    finally:
        if db and db.is_connected():
            db.close()


def eliminar_plan(id_programacion):

    db = get_connection()

    if db is None:
        return False

    try:
        cursor = db.cursor()

        cursor.execute("""
            DELETE FROM programacion
            WHERE id_programacion = %s
        """, (id_programacion,))

        db.commit()

        cursor.close()

        return True

    except Error as e:
        print(f"Error al eliminar plan: {e}")
        return False

    finally:
        if db and db.is_connected():
            db.close()

# ==================================================
# PROGRAMACIÓN
# ==================================================

def obtener_planes_con_equipo():

    db = get_connection()

    if db is None:
        return []

    try:
        cursor = db.cursor(dictionary=True)

        cursor.execute("""
            SELECT
                p.*,
                e.nombre_equipo,
                e.codigo_inventario,
                e.ubicacion
            FROM programacion p
            LEFT JOIN equipos e ON p.id_equipo = e.id_equipo
            ORDER BY
                FIELD(p.prioridad, 'Urgente', 'Alta', 'Media', 'Baja'),
                p.fecha_sugerida ASC
        """)

        datos = cursor.fetchall()

        cursor.close()

        return datos

    except Error as e:
        print(f"Error al obtener planes con equipo: {e}")
        return []

    finally:
        if db and db.is_connected():
            db.close()


def obtener_planes_pendientes():

    db = get_connection()

    if db is None:
        return []

    try:
        cursor = db.cursor(dictionary=True)

        cursor.execute("""
            SELECT
                p.*,
                e.nombre_equipo,
                e.codigo_inventario
            FROM programacion p
            LEFT JOIN equipos e ON p.id_equipo = e.id_equipo
            WHERE p.estado_plan = 'Pendiente'
            ORDER BY
                FIELD(p.prioridad, 'Urgente', 'Alta', 'Media', 'Baja'),
                p.fecha_sugerida ASC
        """)

        datos = cursor.fetchall()

        cursor.close()

        return datos

    except Error as e:
        print(f"Error al obtener planes pendientes: {e}")
        return []

    finally:
        if db and db.is_connected():
            db.close()


def obtener_usuarios_tecnicos():

    db = get_connection()

    if db is None:
        return []

    try:
        cursor = db.cursor(dictionary=True)

        cursor.execute("""
            SELECT id_tecnico, nombre_completo
            FROM usuarios
            WHERE activo = 1
            ORDER BY nombre_completo ASC
        """)

        datos = cursor.fetchall()

        cursor.close()

        return datos

    except Error as e:
        print(f"Error al obtener técnicos: {e}")
        return []

    finally:
        if db and db.is_connected():
            db.close()


def asignar_tecnico_plan(id_programacion, datos):
    """
    datos = (id_tecnico, fecha_ejecucion, estado_plan)
    Solo actualiza los campos de asignación del plan.
    """

    db = get_connection()

    if db is None:
        return False

    try:
        cursor = db.cursor()

        query = """
        UPDATE programacion
        SET
            estado_plan    = %s
        WHERE id_programacion = %s
        """

        id_tecnico, fecha_ejecucion, estado_plan = datos

        cursor.execute(query, (estado_plan, id_programacion))

        db.commit()

        cursor.close()

        return True

    except Error as e:
        print(f"Error al asignar técnico: {e}")
        return False

    finally:
        if db and db.is_connected():
            db.close()

def obtener_ordenes_trabajo():
 
    db = get_connection()
 
    if db is None:
        return []
 
    try:
        cursor = db.cursor(dictionary=True)
        cursor.execute("""
            SELECT *
            FROM ordenes_trabajo
            ORDER BY id_ot DESC
        """)
        datos = cursor.fetchall()
        cursor.close()
        return datos
 
    except Error as e:
        print(f"Error al obtener órdenes de trabajo: {e}")
        return []
 
    finally:
        if db and db.is_connected():
            db.close()
 
 
def obtener_orden_trabajo(id_ot):
 
    db = get_connection()
 
    if db is None:
        return None
 
    try:
        cursor = db.cursor(dictionary=True)
        cursor.execute("SELECT * FROM ordenes_trabajo WHERE id_ot = %s", (id_ot,))
        dato = cursor.fetchone()
        cursor.close()
        return dato
 
    except Error as e:
        print(f"Error al obtener OT: {e}")
        return None
 
    finally:
        if db and db.is_connected():
            db.close()
 
 
def eliminar_orden_trabajo(id_ot):
 
    db = get_connection()
 
    if db is None:
        return False
 
    try:
        cursor = db.cursor()
        cursor.execute("DELETE FROM ordenes_trabajo WHERE id_ot = %s", (id_ot,))
        db.commit()
        cursor.close()
        return True
 
    except Error as e:
        print(f"Error al eliminar OT: {e}")
        return False
 
    finally:
        if db and db.is_connected():
            db.close()

def obtener_solicitudes():
 
    db = get_connection()
 
    if db is None:
        return []
 
    try:
        cursor = db.cursor(dictionary=True)
        cursor.execute("""
            SELECT *
            FROM solicitudes_mantenimiento
            ORDER BY id_sol DESC
        """)
        datos = cursor.fetchall()
        cursor.close()
        return datos
 
    except Error as e:
        print(f"Error al obtener solicitudes: {e}")
        return []
 
    finally:
        if db and db.is_connected():
            db.close()
 
 
def eliminar_solicitud(id_sol):
 
    db = get_connection()
 
    if db is None:
        return False
 
    try:
        cursor = db.cursor()
        cursor.execute(
            "DELETE FROM solicitudes_mantenimiento WHERE id_sol = %s",
            (id_sol,)
        )
        db.commit()
        cursor.close()
        return True
 
    except Error as e:
        print(f"Error al eliminar solicitud: {e}")
        return False
 
    finally:
        if db and db.is_connected():
            db.close()

# ==================================================
# HISTORIAL DE MANTENIMIENTO
# ==================================================

def obtener_historial():

    db = get_connection()

    if db is None:
        return []

    try:
        cursor = db.cursor(dictionary=True)
        cursor.execute("""
            SELECT
                h.*,
                e.nombre_equipo,
                u.nombre_completo AS nombre_tecnico
            FROM historial_mantenimiento h
            LEFT JOIN equipos e ON h.id_equipo = e.id_equipo
            LEFT JOIN usuarios u ON h.id_tecnico = u.id_tecnico
            ORDER BY h.fecha_realizacion DESC, h.id_historial DESC
        """)
        datos = cursor.fetchall()
        cursor.close()
        return datos

    except Error as e:
        print(f"Error al obtener historial: {e}")
        return []

    finally:
        if db and db.is_connected():
            db.close()


def eliminar_historial(id_historial):

    db = get_connection()

    if db is None:
        return False

    try:
        cursor = db.cursor()
        cursor.execute(
            "DELETE FROM historial_mantenimiento WHERE id_historial = %s",
            (id_historial,)
        )
        db.commit()
        cursor.close()
        return True

    except Error as e:
        print(f"Error al eliminar historial: {e}")
        return False

    finally:
        if db and db.is_connected():
            db.close()

def obtener_datos_dashboard():
    """
    Devuelve un diccionario con todos los datos
    que necesita el dashboard en una sola llamada.
    """
 
    db = get_connection()
 
    if db is None:
        return {
            "equipos_activos": 0, "solicitudes_abiertas": 0,
            "planes_pendientes": 0, "ots_recientes": [],
            "programados": 0, "ejecutados": 0,
            "no_ejecutados": 0, "reprogramados": 0,
            "operativos": 0, "no_operativos": 0,
            "tipo_preventivo": 0, "tipo_correctivo": 0,
            "tipo_inspeccion": 0,
        }
 
    resultado = {}
 
    try:
        cursor = db.cursor(dictionary=True)
 
        # Tarjeta 1: Equipos activos
        cursor.execute("""
            SELECT COUNT(*) AS total FROM equipos
            WHERE estado = 'Activo'
        """)
        resultado["equipos_activos"] = cursor.fetchone()["total"]
 
        # Tarjeta 2: Solicitudes abiertas (todas las de la tabla)
        cursor.execute("SELECT COUNT(*) AS total FROM solicitudes_mantenimiento")
        resultado["solicitudes_abiertas"] = cursor.fetchone()["total"]
 
        # Tarjeta 3: Planes pendientes
        cursor.execute("""
            SELECT COUNT(*) AS total FROM programacion
            WHERE estado_plan = 'Pendiente'
        """)
        resultado["planes_pendientes"] = cursor.fetchone()["total"]
 
        # OTs recientes (últimas 6)
        cursor.execute("""
            SELECT id_ot, tecnico_ot, fecha_inicio, estado_final
            FROM ordenes_trabajo
            ORDER BY id_ot DESC
            LIMIT 6
        """)
        resultado["ots_recientes"] = cursor.fetchall()
 
        # Indicadores cumplimiento (igual que el Excel)
        cursor.execute("""
            SELECT
                COUNT(*) AS programados,
                SUM(CASE WHEN estado_plan = 'Finalizado' THEN 1 ELSE 0 END) AS ejecutados,
                SUM(CASE WHEN estado_plan = 'Cancelado'  THEN 1 ELSE 0 END) AS no_ejecutados,
                SUM(CASE WHEN estado_plan = 'Asignado'   THEN 1 ELSE 0 END) AS reprogramados
            FROM programacion
        """)
        row = cursor.fetchone()
        resultado["programados"]   = row["programados"]   or 0
        resultado["ejecutados"]    = row["ejecutados"]    or 0
        resultado["no_ejecutados"] = row["no_ejecutados"] or 0
        resultado["reprogramados"] = row["reprogramados"] or 0
 
        # Equipos por estado actual
        cursor.execute("""
            SELECT
                SUM(CASE WHEN estado_actual = 'Operativo'    THEN 1 ELSE 0 END) AS operativos,
                SUM(CASE WHEN estado_actual = 'No Operativo' THEN 1 ELSE 0 END) AS no_operativos
            FROM equipos
        """)
        row = cursor.fetchone()
        resultado["operativos"]    = row["operativos"]    or 0
        resultado["no_operativos"] = row["no_operativos"] or 0
 
        # Mantenimientos por tipo (desde historial)
        cursor.execute("""
            SELECT
                SUM(CASE WHEN tipo_mantenimiento = 'Preventivo'  THEN 1 ELSE 0 END) AS preventivo,
                SUM(CASE WHEN tipo_mantenimiento = 'Correctivo'  THEN 1 ELSE 0 END) AS correctivo,
                SUM(CASE WHEN tipo_mantenimiento = 'Inspección'  THEN 1 ELSE 0 END) AS inspeccion
            FROM historial_mantenimiento
        """)
        row = cursor.fetchone()
        resultado["tipo_preventivo"] = row["preventivo"] or 0
        resultado["tipo_correctivo"] = row["correctivo"] or 0
        resultado["tipo_inspeccion"] = row["inspeccion"] or 0
 
        cursor.close()
 
    except Error as e:
        print(f"Error al obtener datos del dashboard: {e}")
 
    finally:
        if db and db.is_connected():
            db.close()
 
    return resultado