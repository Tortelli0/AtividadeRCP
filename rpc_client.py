import xmlrpc.client

servidor = xmlrpc.client.ServerProxy('http://localhost:8000')

print("Cliente XML-RPC - Validacao de CPF (digite 'sair' para encerrar)")
while True:
    cpf = input("\nDigite um CPF para validar: ")
    if cpf.lower() == 'sair':
        break
    resultado = servidor.ValidaCPF(cpf)
    if resultado:
        print(f"CPF '{cpf}' e VALIDO.")
    else:
        print(f"CPF '{cpf}' e INVALIDO.")
