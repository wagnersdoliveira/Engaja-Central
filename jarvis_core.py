import os
import requests
import json
from datetime import datetime

class JarvisCore:
    def __init__(self):
        self.omniroute_url = "http://localhost:20128/v1/chat/completions"
        self.memory_path = "memory/"
        self.logs_path = "memory/logs/"

    def log_event(self, event_type, data):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_entry = f"[{timestamp}] {event_type}: {json.dumps(data)}\n"
        with open(os.path.join(self.logs_path, "system.log"), "a", encoding="utf-8") as f:
            f.write(log_entry)

    def route_request(self, prompt, model_type="fast"):
        """
        Roteia o pedido para o OmniRouter (20128/20129)
        """
        port = 20128 if model_type == "fast" else 20129
        url = f"http://localhost:{port}/v1/chat/completions"
        
        payload = {
            "model": "default", # OmniRouter gerencia o mapeamento
            "messages": [{"role": "user", "content": prompt}]
        }

        try:
            self.log_event("REQUEST", {"model_type": model_type, "prompt": prompt[:100]})
            # Salva no Raw Memory antes de processar
            raw_file = os.path.join(self.memory_path, "raw", f"req_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt")
            with open(raw_file, "w", encoding="utf-8") as f:
                f.write(prompt)

            # Simulação de resposta enquanto o usuário não faz o primeiro POST real
            # response = requests.post(url, json=payload, timeout=5)
            # return response.json()
            return {"status": "success", "message": f"Jarvis processou via {model_type} router."}
        except Exception as e:
            self.log_event("ERROR", str(e))
            return {"status": "error", "message": str(e)}

if __name__ == "__main__":
    jarvis = JarvisCore()
    print("Jarvis Core carregado e aguardando comandos via OmniRouter.")
