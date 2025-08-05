from utilidades.conexion_db import conectar

def balance_general():
    conn = conectar()
    c = conn.cursor()
    c.execute("SELECT IFNULL(SUM(valor),0) FROM comprobantes_ingreso WHERE estado='VIGENTE'")
    ingresos = c.fetchone()[0]
    c.execute("SELECT IFNULL(SUM(valor),0) FROM comprobantes_egreso WHERE estado='VIGENTE'")
    egresos = c.fetchone()[0]
    balance = ingresos - egresos
    print("\n--- Balance General ---")
    print(f"Total Ingresos: ${ingresos:,.2f}")
    print(f"Total Egresos:  ${egresos:,.2f}")
    print(f"Balance Neto:   ${balance:,.2f}\n")
    conn.close()

def balance_prestamos():
    conn = conectar()
    c = conn.cursor()
    c.execute("SELECT IFNULL(SUM(monto),0) FROM prestamos")
    total = c.fetchone()[0]
    c.execute("SELECT IFNULL(SUM(monto),0) FROM prestamos WHERE estado='VIGENTE'")
    vigente = c.fetchone()[0]
    c.execute("SELECT IFNULL(SUM(monto),0) FROM prestamos WHERE estado='CANCELADO'")
    cancelado = c.fetchone()[0]
    print("\n--- Balance Préstamos ---")
    print(f"Total Otorgado:  ${total:,.2f}")
    print(f"Total Vigente:   ${vigente:,.2f}")
    print(f"Total Cancelado: ${cancelado:,.2f}\n")
    conn.close()

def balance_comprobantes():
    conn = conectar()
    c = conn.cursor()
    c.execute("SELECT IFNULL(SUM(valor),0) FROM comprobantes_ingreso WHERE estado='VIGENTE'")
    ingresos = c.fetchone()[0]
    c.execute("SELECT IFNULL(SUM(valor),0) FROM comprobantes_egreso WHERE estado='VIGENTE'")
    egresos = c.fetchone()[0]
    print("\n--- Balance Comprobantes ---")
    print(f"Total Ingresos: ${ingresos:,.2f}")
    print(f"Total Egresos:  ${egresos:,.2f}\n")
    conn.close()

def exportar_balances():
    print("\nFunción de exportación de balances (PDF/CSV) en desarrollo.")