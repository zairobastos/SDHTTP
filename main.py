from client_comm import CalculadoraCommunicator
import re

# Configuração
SERVER_URL = "https://127.0.0.1:5000"
comm = CalculadoraCommunicator(SERVER_URL)

def decompor_e_resolver(expressao):
  print(f"\n\tIniciando Decomposição Lógica no Cliente para: {expressao}")
  while '(' in expressao:
    match = re.search(r'\(([^()]+)\)', expressao)
    if match:
      conteudo = match.group(1)
      resultado_parcial = resolver_expressao_simples(conteudo)
      expressao = expressao.replace(f"({conteudo})", str(resultado_parcial))
      print(f"Passo Intermediário (Parênteses): {expressao}")
  return resolver_expressao_simples(expressao)

def processar_operacoes(lista_tokens, operadores_alvo):
  """
  Percorre a lista de tokens e resolve as operações que estiverem 
  dentro de 'operadores_alvo' (ex: apenas * e /), chamando o servidor.
  """
  i = 0
  while i < len(lista_tokens):
    token = lista_tokens[i]

    if token in operadores_alvo:
      op1 = float(lista_tokens[i-1])
      op2 = float(lista_tokens[i+1])
      operador = token

      print(f"   [Prioridade {operadores_alvo}] Enviando: {op1} {operador} {op2}")
      resp = comm.send_basic_op(operador, op1, op2)
      
      if resp and 'result' in resp:
        resultado = resp['result']
      else:
        raise Exception("Erro na comunicação com o servidor")

      lista_tokens[i-1:i+2] = [resultado]
      i = 0 
    else:
      i += 1
  return lista_tokens


def resolver_expressao_simples(expr_str):
  """
  Resolve expressões respeitando a precedência matemática:
  1º Multiplicação e Divisão (*, /)
  2º Adição e Subtração (+, -)
  """
  
  tokens = re.split(r'(\+|\-|\*|\/)', str(expr_str).replace(" ", ""))
  tokens = [t for t in tokens if t]

  tokens = processar_operacoes(tokens, ['*', '/'])
  tokens = processar_operacoes(tokens, ['+', '-'])
  return float(tokens[0])

def main():
  while True:
    print("\n" + "="*40)
    print("  CALCULADORA DISTRIBUÍDA (HTTP)")
    print("="*40)
    print("1. Modo Expressão Completa (Cálculo no Server)")
    print("2. Modo Decomposto (Cálculo Passo-a-Passo via Cliente)")
    print("3. Sair")
    
    opcao = input("Escolha uma opção: ")
    
    if opcao == '3':
      break
        
    expressao = input("Digite a expressão (ex: (10+15)*4): ")
    
    if opcao == '1':
      # Implementação onde é calculada inteiramente no servidor
      print("\n[Modo 1] Enviando expressão bruta para o servidor...")
      resp = comm.send_evaluate(expressao)
      if resp:
        print(f" >> RESULTADO FINAL: {resp.get('result', 'Erro')}")
            
    elif opcao == '2':
      # Implementação onde são decompostas nos clientes
      print("\n[Modo 2] Processando localmente e enviando partes...")
      try:
        res = decompor_e_resolver(expressao)
        print(f" >> RESULTADO FINAL: {res}")
      except Exception as e:
        print(f"Erro na decomposição: {e}")

if __name__ == "__main__":
  main()