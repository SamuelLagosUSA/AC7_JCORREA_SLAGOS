import random

class TDA_Pedidos:

    def poblar(self, productos, cantidades, precios):
        for i in range(len(productos)):
            productos[i] = random.randint(1000, 1060)
            cantidades[i] = random.randint(1, 30)
            precios[i] = random.randint(10, 30)

    def sumar_por_codigo(self, productos, cantidades, precios):
        unicos = []
        total_cant = []
        prom_precio = []

        for i in range(len(productos)):
            cod = productos[i]
            if cod not in unicos:
                unicos.append(cod)
                total_cant.append(0)
                prom_precio.append([])

            idx = unicos.index(cod)
            total_cant[idx] += cantidades[i]
            prom_precio[idx].append(precios[i])

        prom_precio_final = [round(sum(x) / len(x), 2) for x in prom_precio]

        return unicos, total_cant, prom_precio_final

    def mostrar(self, unicos, total_cant, promedio, cantidades):
        print("Producto | Total Cantidad | Precio Promedio")
        for i in range(len(unicos)):
            print(f"{unicos[i]} | {total_cant[i]} | {promedio[i]}")

        print("Suma total cantidades:", sum(cantidades))
        print("Promedio general venta:", round(sum(promedio)/len(promedio), 2))


tda = TDA_Pedidos()
n = random.randint(10, 20)

productos = [0] * n
cantidades = [0] * n
precios = [0] * n

tda.poblar(productos, cantidades, precios)

unicos, total_cant, promedio = tda.sumar_por_codigo(productos, cantidades, precios)

tda.mostrar(unicos, total_cant, promedio, cantidades)
