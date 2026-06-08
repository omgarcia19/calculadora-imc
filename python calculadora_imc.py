# ============================================================
#   Proyecto 1: Calculadora de Índice de Masa Corporal (IMC)
#   Materia: Fundamentos de Programación con Python
# ============================================================

# ── CAPTURA DE DATOS DEL USUARIO ────────────────────────────
print("=" * 50)
print("   CALCULADORA DE ÍNDICE DE MASA CORPORAL (IMC)")
print("=" * 50)
print()
print()


nombre          = input("ESCRIBE TU NOMBRE: ")
apellido_paterno = input("ESCRIBE TU APELLIDO PATERNO: ")
apellido_materno = input("ESCRIBE TU APELLIDO MATERNO: ")

# ── VALIDACIÓN DE EDAD ───────────────────────────────────────
while True:
    try:
        edad = int(input("Edad (años):      "))
        if edad <= 0 or edad > 120:
            print(" Error: ingresa una edad válida (1-120).")
        else:
            break
    except ValueError:
        print(" Error: la edad debe ser un número entero.")

# ── VALIDACIÓN DE PESO ───────────────────────────────────────
while True:
    try:
        peso = float(input("Peso (kg):        "))
        if peso <= 0 or peso > 500:
            print(" Error: ingresa un peso válido en kilogramos.")
        else:
            break
    except ValueError:
        print(" Error: el peso debe ser un número (ej. 70.5).")

# ── VALIDACIÓN DE ESTATURA ───────────────────────────────────
while True:
    try:
        estatura = float(input("Estatura (m):     "))
        if estatura <= 0 or estatura > 3:
            print(" Error: ingresa la estatura en metros (ej. 1.75).")
        else:
            break
    except ValueError:
        print(" Error: la estatura debe ser un número (ej. 1.75).")

# ── USO DE OPERADORES ARITMÉTICOS — CÁLCULO DEL IMC ─────────
imc = peso / (estatura ** 2)

# Clasificación según la OMS
if imc < 18.5:
    clasificacion = "Bajo peso"
elif imc < 25.0:
    clasificacion = "Peso normal"
elif imc < 30.0:
    clasificacion = "Sobrepeso"
else:
    clasificacion = "Obesidad"

# ── SALIDA DE DATOS ──────────────────────────────────────────
print()
print("=" * 50)
print("           RESULTADOS")
print("=" * 50)
print(f"  Nombre completo : {nombre} {apellido_paterno} {apellido_materno}")
print(f"  Edad            : {edad} años")
print(f"  Peso            : {peso} kg")
print(f"  Estatura        : {estatura} m")
print(f"  IMC             : {imc:.2f}")
print(f"  Clasificación   : {clasificacion}")
print("=" * 50)