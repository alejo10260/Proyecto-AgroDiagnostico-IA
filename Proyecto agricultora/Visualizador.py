from graphviz import Digraph

class VisualizadorArbol:
    def dibujar(self, nodo):
        graph = Digraph()
        self._agregar_nodo(graph, nodo)
        graph.render("arbol", format="png")

    def _agregar_nodo(self, graph, nodo, padre=None, etiqueta=""):
        nombre = str(id(nodo))

        if nodo.es_hoja():
            texto = f"Causa: {nodo.causa}\nSolución: {nodo.solucion}"
            graph.node(nombre, texto, shape="box", color="green")
        else:
            graph.node(nombre, nodo.pregunta)

        if padre:
            graph.edge(padre, nombre, label=etiqueta)

        if nodo.si:
            self._agregar_nodo(graph, nodo.si, nombre, "Sí")
        if nodo.no:
            self._agregar_nodo(graph, nodo.no, nombre, "No")