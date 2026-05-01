class Nodo:
    def __init__(self, pregunta=None, si=None, no=None, causa=None, solucion=None, opciones=None):
        self.pregunta = pregunta
        self.si = si
        self.no = no
        self.causa = causa
        self.solucion = solucion
        self.opciones = opciones

    # 🔥 ESTE MÉTODO FALTABA
    def es_hoja(self):
        return self.causa is not None and self.solucion is not None