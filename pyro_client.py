import Pyro4

uri = "PYRO:servico.cpf@localhost:9090"
servico = Pyro4.Proxy(uri)

print("Cliente Pyro4 Python - Validacao de CPF (digite 'sair' para encerrar)")
while True:
    cpf = input("\nDigite um CPF para validar: ")
    if cpf.lower() == 'sair':
        break
    resultado = servico.ValidaCPF(cpf)
    if resultado:
        print(f"CPF '{cpf}' e VALIDO.")
    else:
        print(f"CPF '{cpf}' e INVALIDO.")
