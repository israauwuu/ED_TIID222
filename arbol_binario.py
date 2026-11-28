
class Nodo:
    def __init__(self, dato):
        self.dato = dato
        self.izquierdo = None
        self.derecho = None


class ArbolBinario:
    def __init__(self):
        self.raiz = None
        self.nodos = []

    def crear_arbol(self):
        dato = input("Ingresa el nodo raiz: ")
        self.raiz = Nodo(dato)
        self.nodos.append(self.raiz)

    def agregar_nodo(self):

        print("\n========== NODOS DISPONIBLES ==========")

        for i, nodo in enumerate(self.nodos):
            print(f"{i + 1}. {nodo.dato}")

        opcion = int(input("\nSelecciona el nodo padre: "))
        padre = self.nodos[opcion - 1]

        print("\n1. Agregar a la izquierda")
        print("2. Agregar a la derecha")

        posicion = input("Selecciona una opcion: ")

        if posicion == "1":
            dato = input("Ingresa el valor del nuevo nodo: ")
            padre.izquierdo = Nodo(dato)
            self.nodos.append(padre.izquierdo)

        elif posicion == "2":
            dato = input("Ingresa el valor del nuevo nodo: ")
            padre.derecho = Nodo(dato)
            self.nodos.append(padre.derecho)

        print("\nNodo agregado correctamente.")

    def mostrar_arbol(self, nodo, espacio="", es_ultimo=True):

        if nodo is not None:

            print(espacio + ("└── " if es_ultimo else "├── ") + str(nodo.dato))

            espacio += "    " if es_ultimo else "│   "

            if nodo.izquierdo:
                self.mostrar_arbol(nodo.izquierdo, espacio, False)

            if nodo.derecho:
                self.mostrar_arbol(nodo.derecho, espacio, True)


# PROGRAMA PRINCIPAL

arbol = ArbolBinario()

arbol.crear_arbol()

while True:

    print("\n========== ARBOL BINARIO ==========")
    print("1. Agregar nodo")
    print("2. Mostrar arbol")
    print("3. Salir")

    opcion = input("\nSelecciona una opcion: ")

    if opcion == "1":
        arbol.agregar_nodo()

    elif opcion == "2":
        print("\nESTRUCTURA DEL ARBOL:")
        arbol.mostrar_arbol(arbol.raiz)

    elif opcion == "3":
        print("\nPrograma finalizado.")
        break
