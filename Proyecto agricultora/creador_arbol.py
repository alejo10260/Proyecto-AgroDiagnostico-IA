from Nodo import Nodo

class creador_arbol:

    def crear_arbol(self):

        return Nodo(
            "¿Se realizó la revisión de la planta?",

            # NO se ha revisado
            no=Nodo(
                causa="No se ha realizado revisión",
                solucion="Realizar inspección completa de la planta"
            ),

            # SI se ha revisado
            si=Nodo(
                "¿La planta está en buen estado?",

                # SI está bien
                si=Nodo(
                    causa="Planta saludable",
                    solucion="Mantener cuidados normales"
                ),

                # NO está bien
                no=Nodo(
                    pregunta="¿Qué tipo de problema presenta?",
                    opciones={

                        "1": ("Hojas con cambios",
                              Nodo(
                                  "¿Las hojas están amarillas?",
                                  si=Nodo(causa="Falta de nutrientes",
                                          solucion="Aplicar fertilizante cada 15 días"),
                                  no=Nodo(
                                      "¿Las hojas tienen manchas?",
                                      si=Nodo(causa="Hongos",
                                              solucion="Aplicar fungicida"),
                                      no=Nodo(
                                          "¿Las hojas están secas o deformes?",
                                          si=Nodo(causa="Estrés ambiental",
                                                  solucion="Ajustar riego"),
                                          no=Nodo(causa="Otra causa",
                                                  solucion="Revisar más")
                                      )
                                  )
                              )
                        ),

                        "2": ("Presencia de insectos",
                              Nodo(
                                  "¿Hay insectos visibles?",
                                  si=Nodo(causa="Plaga",
                                          solucion="Aplicar insecticida"),
                                  no=Nodo(
                                      "¿Hay daños en hojas?",
                                      si=Nodo(causa="Plaga oculta",
                                              solucion="Aplicar insecticida de contacto"),
                                      no=Nodo(
                                          "¿Hay telarañas?",
                                          si=Nodo(causa="Ácaros",
                                                  solucion="Aplicar acaricida"),
                                          no=Nodo(causa="Otra causa",
                                                  solucion="Revisar planta")
                                      )
                                  )
                              )
                        ),

                        "3": ("Suelo en mal estado",
                              Nodo(
                                  "¿El suelo está muy húmedo?",
                                  si=Nodo(causa="Exceso de agua",
                                          solucion="Reducir riego"),
                                  no=Nodo(
                                      "¿El suelo está seco?",
                                      si=Nodo(causa="Falta de agua",
                                              solucion="Aumentar riego"),
                                      no=Nodo(
                                          "¿El suelo está compacto?",
                                          si=Nodo(causa="Mala aireación",
                                                  solucion="Airear suelo"),
                                          no=Nodo(causa="Otra causa",
                                                  solucion="Revisar nutrientes")
                                      )
                                  )
                              )
                        ),

                        "4": ("Crecimiento anormal",
                              Nodo(
                                  "¿La planta crece lento?",
                                  si=Nodo(causa="Falta de nutrientes",
                                          solucion="Fertilizar"),
                                  no=Nodo(
                                      "¿Las hojas son pequeñas?",
                                      si=Nodo(causa="Problema ambiental",
                                              solucion="Ajustar luz"),
                                      no=Nodo(
                                          "¿Está débil o torcida?",
                                          si=Nodo(causa="Problema estructural",
                                                  solucion="Usar soporte"),
                                          no=Nodo(causa="Otra causa",
                                                  solucion="Revisar condiciones")
                                      )
                                  )
                              )
                        )
                    }
                )
            )
        )