#=================================
# Fase 5 - Evaluacion final POA 
# Programa de audotoria de inventarios
#=================================

# matriz de articulos 
inventario =[
    [101, "teclado ", 5 , 10],
    [102, "mouse", 15, 10],
    [103, "monitor", 3, 8],
    [104, "USB", 20, 15],
    [105, "audifonos", 2, 7]
]

# funcion para calcular cantidad a pedir
def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0
    return cantidad
#titulo
print("Programa de auditoria de inventarios")

# recorrer la matriz 
for articulo in inventario:
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    pedido = calcular_pedido(stock_actual, stock_minimo)
    
    print(f"articulo:{nombre}")
    print(f"cantidad a pedir: {pedido}")
    print("-------------------------------")