from balances.balance_general import calcular_balance_general
from balances.balance_prestamos import balance_prestamos
from balances.balance_comprobantes import balance_comprobantes

def menu_balances():
    while True:
        print("""
--- MÓDULO BALANCES ---
1. Balance General
2. Balance de Créditos/Préstamos
3. Balance de Comprobantes Ingreso/Egreso
4. Volver al menú principal
""")
        op = input("Seleccione opción: ")
        if op == "1":
            calcular_balance_general()
        elif op == "2":
            balance_prestamos()
        elif op == "3":
            balance_comprobantes()
        elif op == "4":
            break
        else:
            print("Opción inválida.")