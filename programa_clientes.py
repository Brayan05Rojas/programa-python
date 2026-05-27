# Matriz con datos de clientes

clientes = [
    [101, 200, 10],
    [102, 45, 2],
    [103, 120, 5],
    [104, 300, 15],
    [105, 70, 1]
]

# Función para clasificar el compromiso

def clasificar_compromiso(duracion, clics):

    if duracion > 180 and clics > 8:
        return "Alto"

    elif duracion < 60 or clics < 3:
        return "Bajo"

    else:
        return "Medio"

# Mostrar resultados

print("INFORME DE CLASIFICACIÓN")
print("-" * 40)

for cliente in clientes:

    id_cliente = cliente[0]
    duracion = cliente[1]
    clics = cliente[2]

    clasificacion = clasificar_compromiso(duracion, clics)

    print("ID:", id_cliente)
    print("Duración:", duracion)
    print("Clics:", clics)
    print("Clasificación:", clasificacion)
    print("-" * 40)