import random

class TDA_Estudiantes:

    def poblar(self, codigos, nombres, notas):
        for i in range(len(codigos)):
            codigos[i] = random.randint(1000, 9999)
            nombres[i] = "Est_" + str(i+1)
            p1 = round(random.uniform(0, 5), 2)
            p2 = round(random.uniform(0, 5), 2)
            p3 = round(random.uniform(0, 5), 2)
            definitiva = round(p1*0.30 + p2*0.30 + p3*0.40, 2)
            notas[i][0] = p1
            notas[i][1] = p2
            notas[i][2] = p3
            notas[i][3] = definitiva

    def ordenar_insercion(self, codigos, nombres, notas):
        for i in range(1, len(codigos)):
            key_cod = codigos[i]
            key_nom = nombres[i]
            key_not = notas[i].copy()
            j = i - 1
            while j >= 0 and codigos[j] > key_cod:
                codigos[j+1] = codigos[j]
                nombres[j+1] = nombres[j]
                notas[j+1] = notas[j]
                j -= 1
            codigos[j+1] = key_cod
            nombres[j+1] = key_nom
            notas[j+1] = key_not

    def busqueda_binaria(self, codigos, notas, codigo_buscar):
        inicio = 0
        fin = len(codigos) - 1
        while inicio <= fin:
            mid = (inicio + fin) // 2
            if codigos[mid] == codigo_buscar:
                p1, p2, p3, definitiva = notas[mid]
                return mid, p1, p2, p3, definitiva
            elif codigo_buscar < codigos[mid]:
                fin = mid - 1
            else:
                inicio = mid + 1
        return None

    def mostrar_descendente_definitiva(self, codigos, nombres, notas):
        combinado = list(zip(codigos, nombres, notas))
        combinado.sort(key=lambda x: x[2][3], reverse=True)
        print("CODIGO | NOMBRE | P1 | P2 | P3 | DEFINITIVA")
        for cod, nom, nota in combinado:
            print(f"{cod} | {nom} | {nota[0]} | {nota[1]} | {nota[2]} | {nota[3]}")

tda = TDA_Estudiantes()
n = 10
codigos = [0] * n
nombres = [""] * n
notas = [[0]*4 for _ in range(n)]

tda.poblar(codigos, nombres, notas)
tda.ordenar_insercion(codigos, nombres, notas)
tda.mostrar_descendente_definitiva(codigos, nombres, notas)

codigo_buscar = codigos[5]
resultado = tda.busqueda_binaria(codigos, notas, codigo_buscar)

if resultado:
    idx, p1, p2, p3, definitiva = resultado
    print("Encontrado")
    print(codigo_buscar, p1, p2, p3, definitiva)
else:
    print("No encontrado")
