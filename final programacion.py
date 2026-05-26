
inventario = [
    ["D001", "Balones Fútbol", 12, 25],
    ["D002", "Raquetas Tenis", 8, 10],
    ["D003", "Goggles Natación", 30, 20],
    ["D004", "Pesas 5kg", 4, 15],
    ["D005", "Mats de Yoga", 18, 15]
]

def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


print("REPORTE DE INVENTARIO DEPORTIVO Y PEDIDOS:")
print("-" * 60)
# Cabecera de la tabla ajustada
print(f"{'Artículo':<20} | {'Stock Actual':<12} | {'Cantidad a pedir':<15}")
print("-" * 60)

for articulo in inventario:
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]
    
    
    cantidad_pedir = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
    
  
    print(f"{nombre:<20} | {stock_actual:<12} | {cantidad_pedir:<15}")

print("-" * 60)
