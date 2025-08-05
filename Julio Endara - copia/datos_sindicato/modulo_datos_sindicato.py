from utilidades.conexion_db import conectar

def mostrar_datos_sindicato():
    conn = conectar()
    c = conn.cursor()
    c.execute("SELECT * FROM datos_sindicato LIMIT 1")
    row = c.fetchone()
    if row:
        print("\n--- Datos del Sindicato ---")
        print(f"Nombre: {row[1]}\nRUC: {row[2]}\nDirección: {row[3]}\nTeléfono: {row[4]}\nEmail: {row[5]}")
    else:
        print("No hay datos del sindicato registrados.")
    conn.close()

def modificar_datos_sindicato():
    conn = conectar()
    c = conn.cursor()
    c.execute("SELECT * FROM datos_sindicato LIMIT 1")
    row = c.fetchone()
    if row:
        print("Actualizando datos. Deje vacío para mantener valor actual.")
        nombre = input(f"Nombre [{row[1]}]: ") or row[1]
        ruc = input(f"RUC [{row[2]}]: ") or row[2]
        direccion = input(f"Dirección [{row[3]}]: ") or row[3]
        telefono = input(f"Teléfono [{row[4]}]: ") or row[4]
        email = input(f"Email [{row[5]}]: ") or row[5]
        c.execute("""UPDATE datos_sindicato SET nombre_sindicato=?, ruc=?, direccion=?, telefono=?, email=? WHERE id=?""",
                  (nombre, ruc, direccion, telefono, email, row[0]))
        print("Datos actualizados.")
    else:
        print("Ingresando nuevos datos del sindicato.")
        nombre = input("Nombre: ")
        ruc = input("RUC: ")
        direccion = input("Dirección: ")
        telefono = input("Teléfono: ")
        email = input("Email: ")
        c.execute("""INSERT INTO datos_sindicato (nombre_sindicato, ruc, direccion, telefono, email)
                     VALUES (?, ?, ?, ?, ?)""", (nombre, ruc, direccion, telefono, email))
        print("Datos registrados.")
    conn.commit()
    conn.close()