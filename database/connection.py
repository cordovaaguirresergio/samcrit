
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

