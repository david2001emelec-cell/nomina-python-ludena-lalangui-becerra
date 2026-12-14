# nomina-python-ludena-lalangui-becerra
Sistema de nómina en Python - Actividad Integradora Unidad 2
# Sistema de Nómina en Python

**Autores:** Wilson Ludeña, Carlos Lalangui, Franklin Becerra  
**Asignatura:** Programación I – Unidad 2  
**Carrera:** Ingeniería en Redes Inteligentes y Ciberseguridad

## Tabla de mejoras de los colaboradores

| Colaborador | Usuario de GitHub | Mejora realizada | Código de la Mejora |
| :--- | :--- | :--- | :--- |
| Wilson Ludeña (Dueño) | david2001emelec-cell | Agrega formato de fecha y hora en el recibo | `import datetime`<br>`fecha_actual = datetime.datetime.now().strftime("%d/%m/%Y %H:%M")`<br>`print(f"Fecha : {fecha_actual}")` |
| Carlos Lalangui | carloslalangui | Agrega cálculo de comisiones por ventas | `tiene_comisiones = input("¿Comisiones? (S/N): ").upper()`<br>`comisiones = pedir_float("Monto: ") if tiene_comisiones == 'S' else 0.0` |
| Franklin Becerra | becerrafranklin35-dev | Calcula el fondo de reserva (8.33%) | `fondo_reserva = sueldo_base * 0.0833` |