import utilidades.conexion_db as db

def balance_prestamos():
    conexion = db.conectar()
    cursor = conexion.cursor()
    cursor.execute("SELECT IFNULL(SUM(monto),0) FROM prestamos")
    total_otorgado = cursor.fetchone()[0]
    cursor.execute("SELECT IFNULL(SUM(monto),0) FROM prestamos WHERE estado='CANCELADO'")
    total_cancelado = cursor.fetchone()[0]
    cursor.execute("SELECT IFNULL(SUM(monto),0) FROM prestamos WHERE estado='VIGENTE'")
    total_vigente = cursor.fetchone()[0]
    print("\n=== Balance de Préstamos ===")
    print(f"Total Otorgado: ${total_otorgado:,.2f}")
    print(f"Total Cancelado: ${total_cancelado:,.2f}")
    print(f"Total Vigente:   ${total_vigente:,.2f}\n")
    conexion.close()