# nomina-python-ludena-lalangui-becerra
Sistema de nómina en Python - Actividad Integradora Unidad 2
# Sistema de Nómina en Python

**Autores:** Wilson Ludeña, Carlos Lalangui, Franklin Becerra  
**Asignatura:** Programación I – Unidad 2  
**Carrera:** Ingeniería en Redes Inteligentes y Ciberseguridad

## Descripción del Proyecto
Programa de consola que calcula el rol de pagos mensual de un empleado. Valida la cédula ecuatoriana mediante el dígito verificador, calcula horas extra, bonos, comisiones, fondo de reserva, descuentos de ley (IESS) y muestra un recibo detallado con fecha y hora.


## Instrucciones de ejecución
- **Windows:** `py nomina.py`
- **macOS / Linux:** `python3 nomina.py`

<<<<<<< HEAD
<<<<<<< HEAD
=======
=======
>>>>>>> a0409c8e1c3cdf36c3513bf714cfad89b57078e3
## Recibo generado (Ejemplo en texto)


=======================================================
             RECIBO DE PAGO MENSUAL
=======================================================
Empleado : Wilson Ludeña
Cédula   : 0750554677
Cargo    : Ing en redes
Fecha    : 13/12/2026 21:39
-------------------------------------------------------
INGRESOS
  Sueldo base            : $    800.00
  Horas extra (20h)      : $    100.00
  Bono adicional         : $     50.00
  Comisiones por ventas  : $     20.00
  Fondo de reserva       : $     66.64
  TOTAL INGRESOS         : $  1,036.64
-------------------------------------------------------
DESCUENTOS
  Aporte personal IESS   : $     97.96
  Anticipos/préstamos    : $     40.00
  TOTAL DESCUENTOS       : $    137.96
=======================================================
  SUELDO NETO A RECIBIR  : $    898.68
  Clasificación          : Rango medio
=======================================================
<<<<<<< HEAD
>>>>>>> a0409c8e1c3cdf36c3513bf714cfad89b57078e3
=======
>>>>>>> a0409c8e1c3cdf36c3513bf714cfad89b57078e3

## Tabla de mejoras de los colaboradores

| Colaborador | Usuario de GitHub | Mejora realizada | Código de la Mejora |
| :--- | :--- | :--- | :--- |
| Wilson Ludeña (Dueño) | david2001emelec-cell | Agrega formato de fecha y hora en el recibo | `import datetime`<br>`fecha_actual = datetime.datetime.now().strftime("%d/%m/%Y %H:%M")`<br>`print(f"Fecha : {fecha_actual}")` |
| Carlos Lalangui | carloslalangui | Agrega cálculo de comisiones por ventas | `tiene_comisiones = input("¿Comisiones? (S/N): ").upper()`<br>`comisiones = pedir_float("Monto: ") if tiene_comisiones == 'S' else 0.0` |
| Franklin Becerra | becerrafranklin35-dev | Calcula el fondo de reserva (8.33%) | `fondo_reserva = sueldo_base * 0.0833` |
