using Razorvine.Pyro;

Console.Write("Digite um CPF para validar: ");
string cpf = Console.ReadLine() ?? "";

var uri = new PyroURI("PYRO:servico.cpf@localhost:9090");
using var proxy = new PyroProxy(uri);

bool resultado = (bool)proxy.call("ValidaCPF", cpf);

if (resultado)
    Console.WriteLine($"CPF '{cpf}' e VALIDO.");
else
    Console.WriteLine($"CPF '{cpf}' e INVALIDO.");
