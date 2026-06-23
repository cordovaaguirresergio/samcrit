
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

        query = """
        SELECT
            f.*,
            e.codigo_inventario,
            e.nombre_equipo,
            e.marca,
            e.modelo
        FROM ficha_tecnica f
        INNER JOIN equipos e
            ON f.id_equipo = e.id_equipo
        ORDER BY e.nombre_equipo
        """

        cursor.execute(query)

        resultado = cursor.fetchall()

        cursor.close()

        return resultado

    except Error as e:

        print(f"Error al obtener fichas técnicas: {e}")
        return []

    finally:

        if db and db.is_connected():
            db.close()


def obtener_ficha_por_equipo(id_equipo):

    db = get_connection()

    if db is None:
        return None

    try:

        cursor = db.cursor(dictionary=True)

        query = """
        SELECT *
        FROM fichas_tecnicas
        WHERE id_equipo = %s
        """

        cursor.execute(query, (id_equipo,))

        resultado = cursor.fetchone()

        cursor.close()

        return resultado

    except Error as e:

        print(f"Error al obtener ficha: {e}")
        return None

    finally:

        if db and db.is_connected():
            db.close()


def guardar_ficha_tecnica(datos):

    db = get_connection()

    if db is None:
        return False

    try:

        cursor = db.cursor()

        query = """
        INSERT INTO ficha_tecnica
        (
            id_equipo,
            funcion,
            caracteristicas,
            peso,
            altura,
            ancho,
            largo,
            refacciones_criticas,
            insumos,
            proveedor_mant_tipo,
            proveedor_mant_nombre,
            proveedores_refacciones,
            proveedores_insumos,
            estado_observaciones,
            elaboro,
            fecha_elaboracion,
            fecha_revision,
            foto_url
        )
        VALUES
        (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
        """

        cursor.execute(query, datos)

        db.commit()

        cursor.close()

        return True

    except Error as e:

        print(f"Error al guardar ficha técnica: {e}")
        return False

    finally:

        if db and db.is_connected():
            db.close()


def actualizar_ficha_tecnica(id_equipo, datos):

    db = get_connection()

    if db is None:
        return False

    try:

        cursor = db.cursor()

        query = """
        UPDATE ficha_tecnica
        SET
            funcion=%s,
            caracteristicas=%s,
            peso=%s,
            altura=%s,
            ancho=%s,
            largo=%s,
            refacciones_criticas=%s,
            insumos=%s,
            proveedor_mant_tipo=%s,
            proveedor_mant_nombre=%s,
            proveedores_refacciones=%s,
            proveedores_insumos=%s,
            estado_observaciones=%s,
            elaboro=%s,
            fecha_elaboracion=%s,
            fecha_revision=%s,
            foto_url=%s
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

        print(f"Error al actualizar ficha técnica: {e}")
        return False

    finally:

        if db and db.is_connected():
            db.close()


def eliminar_ficha_tecnica(id_equipo):

    db = get_connection()

    if db is None:
        return False

    try:

        cursor = db.cursor()

        cursor.execute(
            """
            DELETE FROM ficha_tecnica
            WHERE id_equipo=%s
            """,
            (id_equipo,)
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


