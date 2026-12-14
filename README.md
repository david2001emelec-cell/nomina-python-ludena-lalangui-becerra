# nomina-python-ludena-lalangui-becerra
Sistema de nómina en Python - Actividad Integradora Unidad 2
# Sistema de Nómina en Python

**Autores:** Wilson Ludeña, Carlos Lalangui, Franklin Becerra  
**Asignatura:** Programación I – Unidad 2  
**Carrera:** Ingeniería en Redes Inteligentes y Ciberseguridad

## Descripción del Proyecto
Este programa de consola calcula el rol de pagos mensual de un empleado. Incluye validación de cédula ecuatoriana (dígito verificador), cálculo de horas extra, bonos, descuentos de ley (IESS), comisiones, fondo de reserva y genera un recibo detallado con fecha y hora.

## Instrucciones de ejecución
- **Windows:** `py nomina.py`
- **macOS / Linux:** `python3 nomina.py`

## Captura del recibo generado
*(Aquí debes subir la imagen de tu recibo final, la de la Figura 10. Puedes arrastrarla directo a GitHub o poner el enlace).*

## Tabla de mejoras de los colaboradores

| Colaborador | Usuario de GitHub | Mejora realizada | Enlace al Commit |
|-------------|-------------------|------------------|------------------|
| Wilson Ludeña (Dueño) | david2001emelec-cell | Agrega formato de fecha y hora en el recibo |import datetime, fecha_actual = datetime.datetime.now().strftime("%d/%m/%Y %H:%M")
    print(f"Fecha    : {fecha_actual}") |
| Carlos Lalangui | carloslalangui | Agrega cálculo de comisiones por ventas | [ Mejora: Comisiones por ventas
tiene_comisiones = input("¿El empleado tiene comisiones por ventas? (S/N): ").strip().upper()
comisiones = 0.0
if tiene_comisiones == 'S':
    comisiones = pedir_float("Ingrese el monto total de comisiones (USD): ")
total_ingresos = sueldo_base + pago_horas_extra + bono + comisiones 
print(f"  Comisiones por ventas  : ${comisiones:>10.2f}") |
| Franklin Becerra | becerrafranklin35-dev | Calcula el fondo de reserva (8.33%) | # Mejora: Cálculo del fondo de reserva (8.33%)
fondo_reserva = sueldo_base * 0.0833|