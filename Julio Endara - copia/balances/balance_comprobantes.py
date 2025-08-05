import utilidades.conexion_db as db

def balance_comprobantes():
    conexion = db.conectar()
    cursor = conexion.cursor()
    cursor.execute("""
        SELECT YEAR(fecha) AS anio, IFNULL(SUM(valor),0) as total_ingresos
        FROM comprobantes_ingreso
        WHERE estado='VIGENTE'
        GROUP BY anio
    """)
    ingresos = cursor.fetchall()
    cursor.execute("""
        SELECT YEAR(fecha) AS anio, IFNULL(SUM(valor),0) as total_egresos
        FROM comprobantes_egreso
        WHERE estado='VIGENTE'
        GROUP BY anio
    """)
    egresos = cursor.fetchall()
    print("\nAño\tIngresos\tEgresos")
    anios = set([i[0] for i in ingresos] + [e[0] for e in egresos])
    for anio in sorted(anios):
        ingreso = next((i[1] for i in ingresos if i[0] == anio), 0)
        egreso = next((e[1] for e in egresos if e[0] == anio), 0)
        print(f"{anio}\t${ingreso:,.2f}\t${egreso:,.2f}")
    print()
    conexion.close()