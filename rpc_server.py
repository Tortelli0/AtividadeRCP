from xmlrpc.server import SimpleXMLRPCServer

def valida_cpf(cpf):
    # remove tudo que nao for digito
    apenas_digitos = ''.join(c for c in cpf if c.isdigit())
    valido = len(apenas_digitos) == 11
    print(f"[RPC Server] ValidaCPF chamado com: '{cpf}' -> {'valido' if valido else 'invalido'}")
    return valido

servidor = SimpleXMLRPCServer(('localhost', 8000), logRequests=False)
servidor.register_function(valida_cpf, 'ValidaCPF')

print("Servidor XML-RPC rodando na porta 8000...")
servidor.serve_forever()
