import requests  
import time      
import json      

class CalculadoraCommunicator:
  """
  Classe responsável por toda a comunicação HTTP com o servidor.
  Implementa a política de Retry e encapsula os métodos POST.
  """

  def __init__(self, base_url):
    self.base_url = base_url
    self.max_retries = 3
    self.wait_time = 2

  def _post_request(self, endpoint, payload):
    """
    Método privado genérico para enviar POST com política de RETRY.
    """
    url = f"{self.base_url}{endpoint}"
    
    for attempt in range(1, self.max_retries + 1):
      try:
        print(f"[Log Rede] Tentando conectar a {url} (Tentativa {attempt}/{self.max_retries})...")

        response = requests.post(url, json=payload, timeout=5, verify=False) 
        response.raise_for_status()
        return response.json()
      
      except requests.exceptions.RequestException as e:
        print(f"[Erro Rede] Falha na tentativa {attempt}: {e}")
        if attempt < self.max_retries:
          print(f"[Retry Policy] Aguardando {self.wait_time} segundos antes do próximo retry...")
          time.sleep(self.wait_time)
        else:
          print("[Erro Fatal] Não foi possível contactar o servidor após várias tentativas.")
          return None

  def send_evaluate(self, expression):
    payload = {'expression': expression}
    return self._post_request('/api/evaluate', payload)

  def send_basic_op(self, operation, a, b):
    payload = {'a': a, 'b': b}
    endpoints = {
      '+': '/api/add',
      '-': '/api/sub',
      '*': '/api/mul',
      '/': '/api/div'
    }
    if operation not in endpoints:
      return {'error': 'Operação desconhecida'}
    
    return self._post_request(endpoints[operation], payload)