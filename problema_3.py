def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


# Cada fila contiene el código, el nombre, el stock actual y el mínimo.
inventario = [
    ["A01", "Sensor de temperatura", 7, 10],
    ["A02", "Cable USB", 8, 8],
    ["A03", "Resistencia", 15, 10],
    ["A04", "Interruptor", 0, 5],
    ["A05", "Diodo LED", 9, 10],
]

print("Artículo | Cantidad a pedir")
for codigo, nombre, stock_actual, stock_minimo in inventario:
    cantidad = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
    print(f"{nombre} | {cantidad}")
