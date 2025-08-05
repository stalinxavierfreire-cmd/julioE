# MENÚ VISUAL DEL SISTEMA DEL SINDICATO (ACTUALIZADO)

```
========== SISTEMA SINDICATO ==========
1. Afiliados
2. Comprobantes de Ingreso
3. Comprobantes de Egreso
4. Préstamos
5. Datos de la Base de Datos
6. Salir
```

---

## 1. Afiliados
```
--- MÓDULO AFILIADOS ---
1. Registrar afiliado                  -> registrar_afiliado()
2. Buscar afiliado                     -> buscar_afiliado()
3. Modificar afiliado                  -> modificar_afiliado()
4. Eliminar afiliado                   -> eliminar_afiliado()
5. Listar afiliados                    -> listar_afiliados()
6. Volver al menú principal
Funciones Auxiliares:
   - buscar_afiliado_por_cedula()
```

---

## 2. Comprobantes de Ingreso
```
--- MÓDULO COMPROBANTES DE INGRESO ---
1. Registrar comprobante de ingreso               -> registrar_comprobante_ingreso()
2. Listar comprobantes de ingreso                 -> listar_comprobantes_ingreso()
3. Modificar comprobante de ingreso               -> modificar_comprobante_ingreso()
4. Anular comprobante de ingreso                  -> anular_comprobante_ingreso()
5. Exportar comprobantes de ingreso a PDF         -> exportar_comprobantes_ingreso_pdf()
6. Exportar comprobante individual a PDF (SRI)    -> exportar_comprobante_ingreso_individual_pdf()
7. Volver al menú principal
Funciones Auxiliares:
   - numero_a_letras()
   - buscar_afiliado_por_cedula()
   - generar_numero_comprobante_ingreso()
```

---

## 3. Comprobantes de Egreso
```
--- MÓDULO COMPROBANTES DE EGRESO ---
1. Registrar comprobante de egreso                -> registrar_comprobante_egreso()
2. Listar comprobantes de egreso                  -> listar_comprobantes_egreso()
3. Modificar comprobante de egreso                -> modificar_comprobante_egreso()
4. Anular comprobante de egreso                   -> anular_comprobante_egreso()
5. Exportar comprobantes de egreso a PDF          -> exportar_comprobantes_egreso_pdf()
6. Exportar comprobante individual a PDF (SRI)    -> exportar_comprobante_egreso_individual_pdf()
7. Volver al menú principal
Funciones Auxiliares:
   - numero_a_letras()
   - buscar_afiliado_por_cedula()
   - generar_numero_comprobante_egreso()
```

---

## 4. Préstamos
```
--- MÓDULO PRÉSTAMOS ---
1. Registrar préstamo                 -> registrar_prestamo()
2. Listar préstamos                   -> listar_prestamos()
3. Exportar préstamos a CSV           -> exportar_prestamos_csv()
4. Exportar préstamos a PDF           -> exportar_prestamos_pdf()
5. Volver al menú principal
Funciones Auxiliares:
   - buscar_afiliado_por_cedula()
   - generar_numero_prestamo()
```

---

## 5. Datos de la Base de Datos
```
--- MENÚ DE DATOS EN BASE DE DATOS ---
1. Afiliados
   - cedula (clave primaria)
   - nombres
   - apellidos
   - direccion
   - telefono
   - email
   - nacionalidad 
2. Comprobantes de Ingreso
   - numero (clave primaria)
   - cedula_afiliado (relación a afiliados)
   - nombre_afiliado
   - fecha
   - concepto
   - valor
   - valor_letras
   - estado (VIGENTE/ANULADO)
3. Comprobantes de Egreso
   - numero (clave primaria)
   - cedula_afiliado (relación a afiliados)
   - nombre_afiliado
   - fecha
   - concepto
   - valor
   - valor_letras
   - estado (VIGENTE/ANULADO)
4. Préstamos
   - id (clave primaria autoincremental)
   - cedula_afiliado (relación a afiliados)
   - nombre_afiliado
   - fecha
   - monto
   - tasa (interés anual, %)
   - plazo (en meses)
   - estado (VIGENTE/CANCELADO/...)
5. Otros datos del sindicato
   - nombre_sindicato
   - ruc
   - direccion
   - telefono
   - email
6. Volver al menú principal
```

---

## 6. Salir

---

### FUNCIONES AUXILIARES GLOBALES
- numero_a_letras(numero)
- buscar_afiliado_por_cedula(cedula)
- generar_numero_comprobante_ingreso()
- generar_numero_comprobante_egreso()
- generar_numero_prestamo()
```