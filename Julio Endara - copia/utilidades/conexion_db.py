import sqlite3

DB_NAME = "sindicato.db"

def conectar():
    conn = sqlite3.connect(DB_NAME)
    return conn

def crear_tablas():
    conn = conectar()
    c = conn.cursor()
    # Afiliados
    c.execute("""
    CREATE TABLE IF NOT EXISTS afiliados (
        cedula TEXT PRIMARY KEY,
        nombres TEXT,
        apellidos TEXT,
        direccion TEXT,
        telefono TEXT,
        email TEXT,
        nacionalidad TEXT
    )
    """)
    # Comprobantes de Ingreso
    c.execute("""
    CREATE TABLE IF NOT EXISTS comprobantes_ingreso (
        numero INTEGER PRIMARY KEY AUTOINCREMENT,
        cedula_afiliado TEXT,
        nombre_afiliado TEXT,
        fecha TEXT,
        concepto TEXT,
        valor REAL,
        valor_letras TEXT,
        estado TEXT,
        FOREIGN KEY (cedula_afiliado) REFERENCES afiliados(cedula)
    )
    """)
    # Comprobantes de Egreso
    c.execute("""
    CREATE TABLE IF NOT EXISTS comprobantes_egreso (
        numero INTEGER PRIMARY KEY AUTOINCREMENT,
        cedula_afiliado TEXT,
        nombre_afiliado TEXT,
        fecha TEXT,
        concepto TEXT,
        valor REAL,
        valor_letras TEXT,
        estado TEXT,
        FOREIGN KEY (cedula_afiliado) REFERENCES afiliados(cedula)
    )
    """)
    # Prestamos
    c.execute("""
    CREATE TABLE IF NOT EXISTS prestamos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        cedula_afiliado TEXT,
        nombre_afiliado TEXT,
        fecha TEXT,
        monto REAL,
        tasa REAL,
        plazo INTEGER,
        estado TEXT,
        FOREIGN KEY (cedula_afiliado) REFERENCES afiliados(cedula)
    )
    """)
    # Datos sindicato
    c.execute("""
    CREATE TABLE IF NOT EXISTS datos_sindicato (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre_sindicato TEXT,
        ruc TEXT,
        direccion TEXT,
        telefono TEXT,
        email TEXT
    )
    """)
    conn.commit()
    conn.close()