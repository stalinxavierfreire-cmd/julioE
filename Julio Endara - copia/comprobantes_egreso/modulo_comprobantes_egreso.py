from utilidades.conexion_db import conectar

def registrar_comprobante_egreso():
    print("\n--- Registrar Comprobante de Egreso ---")
    cedula = input("Cédula del afiliado: ")
    conn = conectar()
    c = conn.cursor()
    c.execute("SELECT nombres, apellidos FROM afiliados WHERE cedula=?", (cedula,))
    row = c.fetchone()
    if not row:
        print("Afiliado no existe.")
        conn.close()
        return
    nombre_afiliado = f"{row[0]} {row[1]}"
    fecha = input("Fecha (YYYY-MM-DD): ")
    concepto = input("Concepto: ")
    valor = float(input("Valor: "))
    valor_letras = input("Valor en letras: ")
    estado = "VIGENTE"
    c.execute("""INSERT INTO comprobantes_egreso
                 (cedula_afiliado, nombre_afiliado, fecha, concepto, valor, valor_letras, estado)
                 VALUES (?, ?, ?, ?, ?, ?, ?)""",
              (cedula, nombre_afiliado, fecha, concepto, valor, valor_letras, estado))
    conn.commit()
    print("Comprobante de egreso registrado.")
    conn.close()

def listar_comprobantes_egreso():
    print("\n--- Listar Comprobantes de Egreso ---")
    conn = conectar()
    c = conn.cursor()
    c.execute("SELECT numero, cedula_afiliado, nombre_afiliado, fecha, concepto, valor, estado FROM comprobantes_egreso")
    rows = c.fetchall()
    for row in rows:
        print(f"#{row[0]} | {row[2]} | {row[3]} | {row[4]} | ${row[5]:,.2f} | {row[6]}")
    if not rows:
        print("No hay comprobantes registrados.")
    conn.close()

def modificar_comprobante_egreso():
    print("\n--- Modificar Comprobante de Egreso ---")
    numero = input("Número del comprobante: ")
    conn = conectar()
    c = conn.cursor()
    c.execute("SELECT * FROM comprobantes_egreso WHERE numero=?", (numero,))
    row = c.fetchone()
    if not row:
        print("No existe comprobante.")
        conn.close()
        return
    fecha = input(f"Fecha [{row[3]}]: ") or row[3]
    concepto = input(f"Concepto [{row[4]}]: ") or row[4]
    valor = input(f"Valor [{row[5]}]: ") or row[5]
    valor_letras = input(f"Valor en letras [{row[6]}]: ") or row[6]
    estado = input(f"Estado [{row[7]}]: ") or row[7]
    c.execute("""UPDATE comprobantes_egreso SET fecha=?, concepto=?, valor=?, valor_letras=?, estado=?
                 WHERE numero=?""",
              (fecha, concepto, valor, valor_letras, estado, numero))
    conn.commit()
    print("Comprobante modificado.")
    conn.close()

def anular_comprobante_egreso():
    print("\n--- Anular Comprobante de Egreso ---")
    numero = input("Número del comprobante: ")
    conn = conectar()
    c = conn.cursor()
    c.execute("UPDATE comprobantes_egreso SET estado='ANULADO' WHERE numero=?", (numero,))
    if c.rowcount:
        print("Comprobante anulado.")
    else:
        print("No existe comprobante.")
    conn.commit()
    conn.close()