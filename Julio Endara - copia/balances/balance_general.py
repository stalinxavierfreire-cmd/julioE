import utilidades.conexion_db as db

def calcular_balance_general():
    conexion = db.conectar()
    cursor = conexion.cursor()
    cursor.execute("SELECT IFNULL(SUM(valor),0) FROM comprobantes_ingreso WHERE estado='VIGENTE'")
    total_ingresos = cursor.fetchone()[0]
    cursor.execute("SELECT IFNULL(SUM(valor),0) FROM comprobantes_egreso WHERE estado='VIGENTE'")
    total_egresos = cursor.fetchone()[0]
    balance = total_ingresos - total_egresos
    print("\n=== Balance General del Sindicato ===")
    print(f"Total Ingresos: ${total_ingresos:,.2f}")
    print(f"Total Egresos: ${total_egresos:,.2f}")
    print(f"Balance Neto:   ${balance:,.2f}\n")
    conexion.close()