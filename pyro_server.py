import Pyro4

# necessario para compatibilidade com o cliente C# (Pyrolite)
Pyro4.config.SERIALIZERS_ACCEPTED = {"serpent", "json", "marshal", "pickle"}
Pyro4.config.SERIALIZER = "serpent"

@Pyro4.expose
class Servico:
    def ValidaCPF(self, cpf):
        apenas_digitos = ''.join(c for c in cpf if c.isdigit())
        valido = len(apenas_digitos) == 11
        print(f"[Pyro Server] ValidaCPF chamado com: '{cpf}' -> {'valido' if valido else 'invalido'}")
        return valido

# porta fixa para o cliente C# conseguir conectar
daemon = Pyro4.Daemon(port=9090)
uri = daemon.register(Servico, objectId="servico.cpf")

print(f"Servidor Pyro4 rodando na porta 9090")
print(f"URI: {uri}")
daemon.requestLoop()
