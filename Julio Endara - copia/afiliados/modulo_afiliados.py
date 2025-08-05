from utilidades.conexion_db import conectar

def registrar_afiliado():
    print("\n--- Registrar Afiliado ---")
    cedula = input("Cédula: ")
    nombres = input("Nombres: ")
    apellidos = input("Apellidos: ")
    direccion = input("Dirección: ")
    telefono = input("Teléfono: ")
    email = input("Email: ")
    nacionalidad = input("Nacionalidad: ")
    conn = conectar()
    c = conn.cursor()
    try:
        c.execute("INSERT INTO afiliados VALUES (?, ?, ?, ?, ?, ?, ?)",
                  (cedula, nombres, apellidos, direccion, telefono, email, nacionalidad))
        conn.commit()
        print("Afiliado registrado correctamente.")
    except Exception as e:
        print("Error al registrar afiliado:", e)
    conn.close()

def buscar_afiliado():
    print("\n--- Buscar Afiliado ---")
    cedula = input("Ingrese cédula: ")
    conn = conectar()
    c = conn.cursor()
    c.execute("SELECT * FROM afiliados WHERE cedula=?", (cedula,))
    row = c.fetchone()
    if row:
        print(f"\nCédula: {row[0]}\nNombres: {row[1]}\nApellidos: {row[2]}\nDirección: {row[3]}\nTeléfono: {row[4]}\nEmail: {row[5]}\nNacionalidad: {row[6]}")
    else:
        print("No se encontró afiliado.")
    conn.close()

def modificar_afiliado():
    print("\n--- Modificar Afiliado ---")
    cedula = input("Ingrese cédula del afiliado a modificar: ")
    conn = conectar()
    c = conn.cursor()
    c.execute("SELECT * FROM afiliados WHERE cedula=?", (cedula,))
    row = c.fetchone()
    if not row:
        print("No existe afiliado.")
        conn.close()
        return
    print("Deje vacío para mantener actual valor.")
    nombres = input(f"Nombres [{row[1]}]: ") or row[1]
    apellidos = input(f"Apellidos [{row[2]}]: ") or row[2]
    direccion = input(f"Dirección [{row[3]}]: ") or row[3]
    telefono = input(f"Teléfono [{row[4]}]: ") or row[4]
    email = input(f"Email [{row[5]}]: ") or row[5]
    nacionalidad = input(f"Nacionalidad [{row[6]}]: ") or row[6]
    c.execute("""UPDATE afiliados SET nombres=?, apellidos=?, direccion=?, telefono=?, email=?, nacionalidad=? 
                 WHERE cedula=?""",
              (nombres, apellidos, direccion, telefono, email, nacionalidad, cedula))
    conn.commit()
    print("Afiliado modificado.")
    conn.close()

def eliminar_afiliado():
    print("\n--- Eliminar Afiliado ---")
    cedula = input("Ingrese cédula: ")
    conn = conectar()
    c = conn.cursor()
    c.execute("DELETE FROM afiliados WHERE cedula=?", (cedula,))
    if c.rowcount:
        print("Afiliado eliminado.")
    else:
        print("No existe afiliado.")
    conn.commit()
    conn.close()

def listar_afiliados():
    print("\n--- Listar Afiliados ---")
    conn = conectar()
    c = conn.cursor()
    c.execute("SELECT * FROM afiliados")
    rows = c.fetchall()
    for row in rows:
        print(f"Cédula: {row[0]}, Nombres: {row[1]}, Apellidos: {row[2]}, Nacionalidad: {row[6]}")
    if not rows:
        print("No hay afiliados registrados.")
    conn.close()