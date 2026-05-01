import http.client
import json

class OllamaService:

    def explicar(self, causa, solucion):
        prompt = f"""
        Eres un experto en agricultura.

        Responde únicamente en español neutro.

        Explica de manera clara y breve:

        - Qué le ocurre a la planta
        - Por qué sucede
        - Cómo solucionarlo paso a paso

        Problema: {causa}
        Solución: {solucion}
        """

        try:
            conn = http.client.HTTPConnection("localhost", 11434)

            payload = json.dumps({
                "model": "llama3.2:1b",
                "prompt": prompt,
                "stream": False,
                
                
            })

            headers = {"Content-Type": "application/json"}

            conn.request("POST", "/api/generate", payload, headers)
            res = conn.getresponse()
            data = res.read()

            respuesta = json.loads(data.decode("utf-8"))
            return respuesta.get("response", "Sin respuesta")

        except Exception as e:
            return f"Error con IA: {e}"