class MotorDiagnostico:
    def __init__(self, arbol, ia):
        self.arbol = arbol
        self.ia = ia

    def ejecutar(self):
        return self._recorrer(self.arbol.raiz)

    def _recorrer(self, nodo):

        # 🔴 CASO FINAL
        if nodo.es_hoja():
            causa = nodo.causa
            solucion = nodo.solucion

            # 👉 SOLO devuelve IA
            explicacion = self.ia.explicar(causa, solucion)
            return explicacion

        # 🔥 MENÚ DE PROBLEMAS
        if hasattr(nodo, "opciones") and nodo.opciones:
            print("\nSeleccione el tipo de problema:")

            for key, (nombre, _) in nodo.opciones.items():
                print(f"{key}. {nombre}")

            while True:
                opcion = input("Opción: ")

                if opcion in nodo.opciones:
                    return self._recorrer(nodo.opciones[opcion][1])

                print("Opción inválida")

        # 🔵 PREGUNTAS SI/NO
        while True:
            respuesta = input(f"{nodo.pregunta} (si/no): ").lower()

            if respuesta in ["si", "no"]:
                break

            print("Responde solo 'si' o 'no'")

        if respuesta == "si":
            return self._recorrer(nodo.si)
        else:
            return self._recorrer(nodo.no)