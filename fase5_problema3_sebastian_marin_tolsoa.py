#ESTUDIANTE: Sebastian Marin Tolosa
#GRUPO: 213022_762
#PROGRAMA: INGENIERIA DE SISTEMAS / FUNDAMENTOS DE PROGRAMACIÓN
inventario =[
    ["L001","Libro 1",20,5],
    ["L002","Libro 2",30,10],
    ["L003","Libro 3",3,15],
    ["L004","Libro 4",5,20],
    ["L005","Libro 5",35,25]
]

def calcular_pedido(stock_actual,stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo-stock_actual
    else:
        return 0

print("=== LISTA DE PEDIDOS ===")
for fila in inventario:
    stock_actual=fila[2]
    stock_minimo=fila[3]
    nombre=fila[1]
    cantidad=calcular_pedido(stock_actual,stock_minimo)
    
    print(f"{nombre} Se deben pedir: {cantidad}")