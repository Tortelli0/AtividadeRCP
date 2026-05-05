using Razorvine.Pyro;

Console.WriteLine("Cliente Pyro4 C# - Validacao de CPF (digite 'sair' para encerrar)");

var uri = new PyroURI("PYRO:servico.cpf@localhost:9090");
using var proxy = new PyroProxy(uri);

while (true)
{
    Console.Write("\nDigite um CPF para validar: ");
    string cpf = Console.ReadLine() ?? "";
    if (cpf.ToLower() == "sair") break;

    bool resultado = (bool)proxy.call("ValidaCPF", cpf);
    if (resultado)
        Console.WriteLine($"CPF '{cpf}' e VALIDO.");
    else
        Console.WriteLine($"CPF '{cpf}' e INVALIDO.");
}
