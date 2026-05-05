import Pyro4

uri = "PYRO:servico.cpf@localhost:9090"
servico = Pyro4.Proxy(uri)

cpf = input("Digite um CPF para validar: ")
resultado = servico.ValidaCPF(cpf)

if resultado:
    print(f"CPF '{cpf}' e VALIDO.")
else:
    print(f"CPF '{cpf}' e INVALIDO.")
