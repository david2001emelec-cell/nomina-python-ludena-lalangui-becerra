import datetime
# ============================================================
# SISTEMA DE NÓMINA - Programación I
<<<<<<< HEAD
# Autor: [WILSON LUDEÑA, CARLOS LALANGUI, FRANKLIN BECERRA]
=======
# Autor: [LUDEÑA,CARLOS,FRANKLIN]
>>>>>>> 96022b636575c98117d2815b72fa59cfdc6b3a19
# Descripción: Calcula el rol de pagos mensual de un empleado,
# validando cédula ecuatoriana y aplicando descuentos de ley.
# ============================================================

def validar_cedula(cedula):
    """
    Valida una cédula ecuatoriana usando el algoritmo del dígito verificador.
    Retorna True si es válida, False en caso contrario.
    """
    # Regla 1: exactamente 10 caracteres y todos numéricos
    if len(cedula) != 10 or not cedula.isdigit():
        return False

    # Regla 2: provincia entre 01 y 24, o 30 (exterior)
    provincia = int(cedula[0:2])
    if not (1 <= provincia <= 24 or provincia == 30):
        return False

    # Regla 3: tercer dígito menor que 6
    if int(cedula[2]) >= 6:
        return False

    # Regla 4 y 5: multiplicar por coeficientes y sumar
    coeficientes = [2, 1, 2, 1, 2, 1, 2, 1, 2]
    suma = 0
    for i in range(9):
        producto = int(cedula[i]) * coeficientes[i]
        if producto > 9:
            producto -= 9
        suma += producto

    # Regla 6: calcular dígito verificador
    residuo = suma % 10
    digito_verificador = 0 if residuo == 0 else 10 - residuo

    # Regla 7: comparar con el décimo dígito
    return digito_verificador == int(cedula[9])


def pedir_float(mensaje, minimo=None, permitir_cero=True):
    """Pide un número decimal con manejo de errores."""
    while True:
        try:
            valor = float(input(mensaje))
            if valor < 0:
                print("  ⚠ El valor no puede ser negativo. Intente de nuevo.")
                continue
            if not permitir_cero and valor == 0:
                print("  ⚠ El valor debe ser mayor que 0. Intente de nuevo.")
                continue
            if minimo is not None and valor < minimo:
                print(f"  ⚠ El valor debe ser al menos {minimo}. Intente de nuevo.")
                continue
            return valor
        except ValueError:
            print("  ⚠ Error: debe ingresar un número válido (sin letras).")


def pedir_int(mensaje, minimo=None, maximo=None):
    """Pide un número entero con manejo de errores."""
    while True:
        try:
            valor = int(input(mensaje))
            if minimo is not None and valor < minimo:
                print(f"  ⚠ El valor no puede ser menor que {minimo}.")
                continue
            if maximo is not None and valor > maximo:
                print(f"  ⚠ El valor no puede ser mayor que {maximo}.")
                continue
            return valor
        except ValueError:
            print("  ⚠ Error: debe ingresar un número entero válido.")


def clasificar_rango(sueldo_neto):
    """Clasifica al empleado según su sueldo neto."""
    if sueldo_neto < 500:
        return "Rango bajo"
    elif sueldo_neto <= 1000:
        return "Rango medio"
    else:
        return "Rango alto"


def main():
    print("=" * 55)
    print("     SISTEMA DE NÓMINA - CÁLCULO DE ROL DE PAGOS")
    print("=" * 55)

    # ---------- 4.1 INGRESO DE DATOS ----------
    nombre = input("Nombre del empleado: ").strip()
    cedula = input("Número de cédula (10 dígitos): ").strip()
    cargo = input("Cargo: ").strip()

    # ---------- 4.2 VALIDACIÓN DE CÉDULA ----------
    if not validar_cedula(cedula):
        print("\n❌ La cédula ingresada NO es válida. No se puede continuar.")
        return

    print("✅ Cédula válida. Continuando con el cálculo...\n")

    sueldo_base = pedir_float("Sueldo base mensual (USD): ", permitir_cero=False)
    horas_extra = pedir_int("Horas extra trabajadas en el mes (0-60): ", minimo=0, maximo=60)
    bono = pedir_float("Bono adicional (USD, puede ser 0): ")
    # Mejora: Comisiones por ventas
tiene_comisiones = input("¿El empleado tiene comisiones por ventas? (S/N): ").strip().upper()
comisiones = 0.0
if tiene_comisiones == 'S':
    comisiones = pedir_float("Ingrese el monto total de comisiones (USD): ")
    anticipos = pedir_float("Anticipos o préstamos a descontar (USD): ")

    # ---------- 4.3 CÁLCULOS ----------
    valor_hora = sueldo_base / 240
    pago_horas_extra = horas_extra * valor_hora * 1.5
    total_ingresos = sueldo_base + pago_horas_extra + bono + comisiones
    aporte_iess = total_ingresos * 0.0945

    # Validación: anticipos no pueden superar los ingresos
    if anticipos > total_ingresos:
        print("\n⚠ Los anticipos no pueden ser mayores que el total de ingresos.")
        print(f"   Total de ingresos: ${total_ingresos:.2f}")
        anticipos = pedir_float("Ingrese nuevamente los anticipos: ")

    total_descuentos = aporte_iess + anticipos
    sueldo_neto = total_ingresos - total_descuentos

    rango = clasificar_rango(sueldo_neto)

    # ---------- 4.5 SALIDA DE DATOS (RECIBO) ----------
    print("\n" + "=" * 55)
    print("             RECIBO DE PAGO MENSUAL")
    print("=" * 55)
    print(f"Empleado : {nombre}")
    print(f"Cédula   : {cedula}")
    print(f"Cargo    : {cargo}")
    fecha_actual = datetime.datetime.now().strftime("%d/%m/%Y %H:%M")
    print(f"Fecha    : {fecha_actual}")
    print("-" * 55)
    print("INGRESOS")
    print(f"  Sueldo base            : ${sueldo_base:>10.2f}")
    print(f"  Horas extra ({horas_extra:>2}h)     : ${pago_horas_extra:>10.2f}")
    print(f"  Bono adicional         : ${bono:>10.2f}")
    print(f"  Comisiones por ventas  : ${comisiones:>10.2f}") 
    print(f"  TOTAL INGRESOS         : ${total_ingresos:>10.2f}")
    print("-" * 55)
    print("DESCUENTOS")
    print(f"  Aporte personal IESS   : ${aporte_iess:>10.2f}")
    print(f"  Anticipos/préstamos    : ${anticipos:>10.2f}")
    print(f"  TOTAL DESCUENTOS       : ${total_descuentos:>10.2f}")
    print("=" * 55)
    print(f"  SUELDO NETO A RECIBIR  : ${sueldo_neto:>10.2f}")
    print(f"  Clasificación          : {rango}")
    print("=" * 55)


if __name__ == "__main__":
    main()