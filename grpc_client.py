import grpc
import usuario_produto_pb2 as pb2
import usuario_produto_pb2_grpc as pb2_grpc

def separador(titulo):
    print("\n" + "=" * 50)
    print(f"  {titulo}")
    print("=" * 50)

def main():
    channel = grpc.insecure_channel('localhost:50051')
    usuario_stub = pb2_grpc.UsuarioServiceStub(channel)
    produto_stub = pb2_grpc.ProdutoServiceStub(channel)

    # ============================================================
    # CRUD DE USUÁRIO
    # ============================================================
    separador("CRUD DE USUÁRIO")

    # 1. Adicionar Usuário
    print("\n[1] Adicionando Usuário...")
    resp = usuario_stub.Adicionar(pb2.AdicionarUsuarioRequest(
        nome="Eduardo Tortelli",
        idade=21
    ))
    print(f"    Sucesso: {resp.sucesso} | {resp.mensagem}")
    print(f"    Usuário criado -> ID: {resp.usuario.id} | Nome: {resp.usuario.nome} | Idade: {resp.usuario.idade}")
    id_usuario = resp.usuario.id

    # 2. Editar Usuário
    print("\n[2] Editando Usuário...")
    resp = usuario_stub.Editar(pb2.EditarUsuarioRequest(
        id=id_usuario,
        nome="grpc – Eduardo Tortelli",
        idade=21
    ))
    print(f"    Sucesso: {resp.sucesso} | {resp.mensagem}")
    print(f"    Usuário editado -> ID: {resp.usuario.id} | Nome: {resp.usuario.nome} | Idade: {resp.usuario.idade}")

    # 3. Listar Usuários
    print("\n[3] Listando Usuários...")
    resp = usuario_stub.Listar(pb2.ListarRequest())
    for u in resp.usuarios:
        print(f"    -> ID: {u.id} | Nome: {u.nome} | Idade: {u.idade}")

    # 4. Excluir Usuário de código 2
    print("\n[4] Excluindo Usuário ID=2...")
    resp = usuario_stub.Excluir(pb2.ExcluirUsuarioRequest(id=2))
    print(f"    Sucesso: {resp.sucesso} | {resp.mensagem}")

    # ============================================================
    # CRUD DE PRODUTO
    # ============================================================
    separador("CRUD DE PRODUTO")

    # 1. Adicionar Produto
    print("\n[1] Adicionando Produto...")
    resp = produto_stub.Adicionar(pb2.AdicionarProdutoRequest(
        descricao="Abc Bolinhas",
        valor=20.24
    ))
    print(f"    Sucesso: {resp.sucesso} | {resp.mensagem}")
    print(f"    Produto criado -> ID: {resp.produto.id} | Descrição: {resp.produto.descricao} | Valor: R${resp.produto.valor:.2f}")
    id_produto = resp.produto.id

    # 2. Editar Produto
    print("\n[2] Editando Produto...")
    resp = produto_stub.Editar(pb2.EditarProdutoRequest(
        id=id_produto,
        descricao="Abc Bolinhas Eduardo Tortelli",
        valor=30.90
    ))
    print(f"    Sucesso: {resp.sucesso} | {resp.mensagem}")
    print(f"    Produto editado -> ID: {resp.produto.id} | Descrição: {resp.produto.descricao} | Valor: R${resp.produto.valor:.2f}")

    # 3. Listar Produtos
    print("\n[3] Listando Produtos...")
    resp = produto_stub.Listar(pb2.ListarRequest())
    for p in resp.produtos:
        print(f"    -> ID: {p.id} | Descrição: {p.descricao} | Valor: R${p.valor:.2f}")

    # 4. Excluir Produto de código 5
    print("\n[4] Excluindo Produto ID=5...")
    resp = produto_stub.Excluir(pb2.ExcluirProdutoRequest(id=5))
    print(f"    Sucesso: {resp.sucesso} | {resp.mensagem}")

    channel.close()

if __name__ == '__main__':
    main()
