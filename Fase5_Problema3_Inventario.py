# Fundamentos de Programación (213022) - Fase 5 Evaluación Final POA
# Estudiante: Fredy Josue Lugo Londoño
# Problema 3: Inventario - cantidad a pedir por artículo

# Matriz de inventario: [código, nombre, stock actual, stock mínimo]
inventario = [
    [101, "Teclado", 5, 10],
    [102, "Mouse", 12, 10],
    [103, "Monitor", 3, 8],
    [104, "Impresora", 7, 7],
    [105, "Auriculares", 2, 6]
]


# Función que calcula la cantidad a pedir de un artículo
def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


# Recorrer la matriz y mostrar resultados
print("REPORTE DE REABASTECIMIENTO")
print("=" * 30)
for articulo in inventario:
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]
    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)
    print("Artículo:", nombre)
    print("Cantidad a pedir:", cantidad_pedir)
    if cantidad_pedir > 0:
        print("Debe solicitar", cantidad_pedir, "unidades")
    else:
        print("No requiere reabastecimiento")
    print("-" * 30)
