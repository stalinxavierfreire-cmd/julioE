from utilidades.conexion_db import conectar

def registrar_prestamo():
    print("\n--- Registrar Préstamo ---")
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
    monto = float(input("Monto: "))
    tasa = float(input("Tasa (% anual): "))
    plazo = int(input("Plazo (meses): "))
    estado = "VIGENTE"
    c.execute("""INSERT INTO prestamos 
                 (cedula_afiliado, nombre_afiliado, fecha, monto, tasa, plazo, estado)
                 VALUES (?, ?, ?, ?, ?, ?, ?)""",
              (cedula, nombre_afiliado, fecha, monto, tasa, plazo, estado))
    conn.commit()
    print("Préstamo registrado.")
    conn.close()

def listar_prestamos():
    print("\n--- Listar Préstamos ---")
    conn = conectar()
    c = conn.cursor()
    c.execute("SELECT id, nombre_afiliado, fecha, monto, tasa, plazo, estado FROM prestamos")
    rows = c.fetchall()
    for row in rows:
        print(f"ID:{row[0]} | {row[1]} | {row[2]} | Monto:${row[3]:,.2f} | Tasa:{row[4]}% | Plazo:{row[5]}m | Estado:{row[6]}")
    if not rows:
        print("No hay préstamos registrados.")
    conn.close()

def modificar_prestamo():
    print("\n--- Modificar Préstamo ---")
    idp = input("ID del préstamo: ")
    conn = conectar()
    c = conn.cursor()
    c.execute("SELECT * FROM prestamos WHERE id=?", (idp,))
    row = c.fetchone()
    if not row:
        print("No existe préstamo.")
        conn.close()
        return
    fecha = input(f"Fecha [{row[3]}]: ") or row[3]
    monto = input(f"Monto [{row[4]}]: ") or row[4]
    tasa = input(f"Tasa [{row[5]}]: ") or row[5]
    plazo = input(f"Plazo [{row[6]}]: ") or row[6]
    estado = input(f"Estado [{row[7]}]: ") or row[7]
    c.execute("""UPDATE prestamos SET fecha=?, monto=?, tasa=?, plazo=?, estado=?
                 WHERE id=?""",
              (fecha, monto, tasa, plazo, estado, idp))
    conn.commit()
    print("Préstamo modificado.")
    conn.close()

def cancelar_prestamo():
    print("\n--- Cancelar Préstamo ---")
    idp = input("ID del préstamo: ")
    conn = conectar()
    c = conn.cursor()
    c.execute("UPDATE prestamos SET estado='CANCELADO' WHERE id=?", (idp,))
    if c.rowcount:
        print("Préstamo cancelado.")
    else:
        print("No existe préstamo.")
    conn.commit()
    conn.close()