import xmlrpc.client

servidor = xmlrpc.client.ServerProxy('http://localhost:8000')

cpf = input("Digite um CPF para validar: ")
resultado = servidor.ValidaCPF(cpf)

if resultado:
    print(f"CPF '{cpf}' e VALIDO.")
else:
    print(f"CPF '{cpf}' e INVALIDO.")
