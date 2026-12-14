# nomina-python-ludena-lalangui-becerra
Sistema de nómina en Python - Actividad Integradora Unidad 2
# Sistema de Nómina en Python

**Autores:** Wilson Ludeña, Carlos Lalangui, Franklin Becerra  
**Asignatura:** Programación I – Unidad 2  
**Carrera:** Ingeniería en Redes Inteligentes y Ciberseguridad

## Tabla de mejoras de los colaboradores

# ============================================================
# TABLA DE MEJORAS DE LOS COLABORADORES
# ============================================================

colaboradores = [
    {
        "nombre": "Wilson Ludeña\n(Dueño)",
        "usuario": "david2001emelec-cell",
        "mejora": "Agrega formato de fecha\ny hora en el recibo",
        "codigo": "import datetime\nfecha_actual = datetime.datetime.now().strftime(\"%d/%m/%Y %H:%M\")\nprint(f\"Fecha : {fecha_actual}\")"
    },
    {
        "nombre": "Carlos Lalangui",
        "usuario": "carloslalangui",
        "mejora": "Agrega cálculo de\ncomisiones por ventas",
        "codigo": "tiene_comisiones = input(\"¿Comisiones? (S/N): \").upper()\ncomisiones = pedir_float(\"Monto: \") if tiene_comisiones == 'S' else 0.0"
    },
    {
        "nombre": "Franklin Becerra",
        "usuario": "becerrafranklin35-dev",
        "mejora": "Calcula el fondo de\nreserva (8.33%)",
        "codigo": "fondo_reserva = sueldo_base * 0.0833"
    }
]

# Definimos los anchos de cada columna
w_nombre = 20
w_usuario = 24
w_mejora = 30
w_codigo = 60

# Función para crear las líneas divisorias (+---+---+)
def crear_linea():
    return "+" + "-"*w_nombre + "+" + "-"*w_usuario + "+" + "-"*w_mejora + "+" + "-"*w_codigo + "+"

# Función para imprimir una fila con soporte para múltiples líneas
def imprimir_fila(col1, col2, col3, col4):
    # Dividimos cada celda por los saltos de línea (\n)
    lineas1 = col1.split('\n')
    lineas2 = col2.split('\n')
    lineas3 = col3.split('\n')
    lineas4 = col4.split('\n')
    
    # Encontramos cuántas líneas tiene la celda más alta
    max_lineas = max(len(lineas1), len(lineas2), len(lineas3), len(lineas4))
    
    # Imprimimos cada línea rellenando con espacios vacíos si una celda tiene menos líneas
    for i in range(max_lineas):
        v1 = lineas1[i] if i < len(lineas1) else ""
        v2 = lineas2[i] if i < len(lineas2) else ""
        v3 = lineas3[i] if i < len(lineas3) else ""
        v4 = lineas4[i] if i < len(lineas4) else ""
        
        print(f"| {v1:<{w_nombre-2}} | {v2:<{w_usuario-2}} | {v3:<{w_mejora-2}} | {v4:<{w_codigo-2}} |")

# --- IMPRESIÓN DE LA TABLA ---
print("\n" + " " * 25 + "TABLA DE MEJORAS DE LOS COLABORADORES\n")
print(crear_linea())
imprimir_fila("Colaborador", "Usuario de GitHub", "Mejora realizada", "Código de la Mejora")
print(crear_linea())

for c in colaboradores:
    imprimir_fila(c["nombre"], c["usuario"], c["mejora"], c["codigo"])
    print(crear_linea())