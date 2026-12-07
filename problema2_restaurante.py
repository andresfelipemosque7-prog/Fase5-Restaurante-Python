# Fase 5 - Evaluación Final POA
# Andrés Felipe Mosquera Córdoba - Grupo 213022_234
# Problema 2: Promociones de un restaurante

menu = [
    ['Hamburguesa', 'Platos fuertes', 25000],
    ['Pollo asado', 'Platos fuertes', 30000],
    ['Arroz con pollo', 'Platos fuertes', 20000],
    ['Pizza', 'Platos fuertes', 35000],
    ['Jugo natural', 'Bebidas', 8000],
    ['Limonada', 'Bebidas', 6000],
    ['Ensalada', 'Entradas', 12000],
    ['Torta de chocolate', 'Postres', 10000]
]

categoria_objetivo = 'Platos fuertes'
umbral = 20000
descuento = 0.15


def calcular_precio_final(categoria, precio_base):
    if categoria == categoria_objetivo and precio_base > umbral:
        return precio_base - precio_base * descuento
    else:
        return precio_base


if __name__ == '__main__':
    print('PROMOCIONES DEL RESTAURANTE')
    print('15% en platos fuertes con precio mayor a $20.000')
    for producto in menu:
        nombre, categoria, precio_base = producto
        precio_final = calcular_precio_final(categoria, precio_base)
        print('-' * 40)
        print('Producto:', nombre)
        print(f'Precio base: ${precio_base:,.0f}'.replace(',', '.'))
        print(f'Precio final: ${precio_final:,.0f}'.replace(',', '.'))
    print('Gracias por consultar nuestro menú.')
