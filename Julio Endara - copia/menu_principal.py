from utilidades.conexion_db import crear_tablas
from afiliados.modulo_afiliados import (
    registrar_afiliado, buscar_afiliado, modificar_afiliado, eliminar_afiliado, listar_afiliados)
from comprobantes_ingreso.modulo_comprobantes_ingreso import (
    registrar_comprobante_ingreso, listar_comprobantes_ingreso, modificar_comprobante_ingreso, anular_comprobante_ingreso)
from comprobantes_egreso.modulo_comprobantes_egreso import (
    registrar_comprobante_egreso, listar_comprobantes_egreso, modificar_comprobante_egreso, anular_comprobante_egreso)
from prestamos.modulo_prestamos import (
    registrar_prestamo, listar_prestamos, modificar_prestamo, cancelar_prestamo)
from balances.modulo_balances import (
    balance_general, balance_prestamos, balance_comprobantes, exportar_balances)
from datos_sindicato.modulo_datos_sindicato import (
    mostrar_datos_sindicato, modificar_datos_sindicato)

def menu_afiliados():
    while True:
        print("""
--- MÓDULO AFILIADOS ---
1. Registrar afiliado
2. Buscar afiliado
3. Modificar afiliado
4. Eliminar afiliado
5. Listar afiliados
6. Volver
""")
        op = input("Opción: ")
        if op == "1": registrar_afiliado()
        elif op == "2": buscar_afiliado()
        elif op == "3": modificar_afiliado()
        elif op == "4": eliminar_afiliado()
        elif op == "5": listar_afiliados()
        elif op == "6": break
        else: print("Opción inválida.")

def menu_comprobantes_ingreso():
    while True:
        print("""
--- MÓDULO COMPROBANTES DE INGRESO ---
1. Registrar comprobante
2. Listar comprobantes
3. Modificar comprobante
4. Anular comprobante
5. Volver
""")
        op = input("Opción: ")
        if op == "1": registrar_comprobante_ingreso()
        elif op == "2": listar_comprobantes_ingreso()
        elif op == "3": modificar_comprobante_ingreso()
        elif op == "4": anular_comprobante_ingreso()
        elif op == "5": break
        else: print("Opción inválida.")

def menu_comprobantes_egreso():
    while True:
        print("""
--- MÓDULO COMPROBANTES DE EGRESO ---
1. Registrar comprobante
2. Listar comprobantes
3. Modificar comprobante
4. Anular comprobante
5. Volver
""")
        op = input("Opción: ")
        if op == "1": registrar_comprobante_egreso()
        elif op == "2": listar_comprobantes_egreso()
        elif op == "3": modificar_comprobante_egreso()
        elif op == "4": anular_comprobante_egreso()
        elif op == "5": break
        else: print("Opción inválida.")

def menu_prestamos():
    while True:
        print("""
--- MÓDULO PRÉSTAMOS ---
1. Registrar préstamo
2. Listar préstamos
3. Modificar préstamo
4. Cancelar préstamo
5. Volver
""")
        op = input("Opción: ")
        if op == "1": registrar_prestamo()
        elif op == "2": listar_prestamos()
        elif op == "3": modificar_prestamo()
        elif op == "4": cancelar_prestamo()
        elif op == "5": break
        else: print("Opción inválida.")

def menu_balances():
    while True:
        print("""
--- MÓDULO BALANCES ---
1. Balance General
2. Balance de Créditos/Préstamos
3. Balance de Comprobantes Ingreso/Egreso
4. Exportar Balances (en desarrollo)
5. Volver
""")
        op = input("Opción: ")
        if op == "1": balance_general()
        elif op == "2": balance_prestamos()
        elif op == "3": balance_comprobantes()
        elif op == "4": exportar_balances()
        elif op == "5": break
        else: print("Opción inválida.")

def menu_datos_bd():
    while True:
        print("""
--- DATOS DEL SINDICATO ---
1. Ver datos
2. Modificar/Ingresar datos
3. Volver
""")
        op = input("Opción: ")
        if op == "1": mostrar_datos_sindicato()
        elif op == "2": modificar_datos_sindicato()
        elif op == "3": break
        else: print("Opción inválida.")

def main():
    crear_tablas()
    while True:
        print("""
========== SISTEMA SINDICATO ==========
1. Afiliados
2. Comprobantes de Ingreso
3. Comprobantes de Egreso
4. Préstamos
5. Balances
6. Datos de la Base de Datos
7. Salir
""")
        op = input("Seleccione opción: ")
        if op == "1": menu_afiliados()
        elif op == "2": menu_comprobantes_ingreso()
        elif op == "3": menu_comprobantes_egreso()
        elif op == "4": menu_prestamos()
        elif op == "5": menu_balances()
        elif op == "6": menu_datos_bd()
        elif op == "7":
            print("¡Hasta pronto!")
            break
        else:
            print("Opción inválida.")

if __name__ == "__main__":
    main()