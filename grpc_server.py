import grpc
from concurrent import futures
import usuario_produto_pb2 as pb2
import usuario_produto_pb2_grpc as pb2_grpc

# ====================================================
# Armazenamento em memória
# ====================================================
usuarios = {}
produtos = {}
proximo_id_usuario = 1
proximo_id_produto = 1

# ====================================================
# Serviço de Usuário
# ====================================================
class UsuarioServiceServicer(pb2_grpc.UsuarioServiceServicer):

    def Adicionar(self, request, context):
        global proximo_id_usuario
        usuario = pb2.Usuario(
            id=proximo_id_usuario,
            nome=request.nome,
            idade=request.idade
        )
        usuarios[proximo_id_usuario] = usuario
        proximo_id_usuario += 1
        print(f"[Usuario] Adicionado: {usuario}")
        return pb2.UsuarioResponse(sucesso=True, mensagem="Usuário adicionado com sucesso.", usuario=usuario)

    def Editar(self, request, context):
        if request.id not in usuarios:
            return pb2.UsuarioResponse(sucesso=False, mensagem=f"Usuário {request.id} não encontrado.")
        usuario = pb2.Usuario(id=request.id, nome=request.nome, idade=request.idade)
        usuarios[request.id] = usuario
        print(f"[Usuario] Editado: {usuario}")
        return pb2.UsuarioResponse(sucesso=True, mensagem="Usuário editado com sucesso.", usuario=usuario)

    def Listar(self, request, context):
        lista = list(usuarios.values())
        print(f"[Usuario] Listar: {len(lista)} usuário(s)")
        return pb2.ListarUsuariosResponse(usuarios=lista)

    def Excluir(self, request, context):
        if request.id not in usuarios:
            return pb2.StatusResponse(sucesso=False, mensagem=f"Usuário {request.id} não encontrado.")
        del usuarios[request.id]
        print(f"[Usuario] Excluído id={request.id}")
        return pb2.StatusResponse(sucesso=True, mensagem=f"Usuário {request.id} excluído com sucesso.")

# ====================================================
# Serviço de Produto
# ====================================================
class ProdutoServiceServicer(pb2_grpc.ProdutoServiceServicer):

    def Adicionar(self, request, context):
        global proximo_id_produto
        produto = pb2.Produto(
            id=proximo_id_produto,
            descricao=request.descricao,
            valor=request.valor
        )
        produtos[proximo_id_produto] = produto
        proximo_id_produto += 1
        print(f"[Produto] Adicionado: {produto}")
        return pb2.ProdutoResponse(sucesso=True, mensagem="Produto adicionado com sucesso.", produto=produto)

    def Editar(self, request, context):
        if request.id not in produtos:
            return pb2.ProdutoResponse(sucesso=False, mensagem=f"Produto {request.id} não encontrado.")
        produto = pb2.Produto(id=request.id, descricao=request.descricao, valor=request.valor)
        produtos[request.id] = produto
        print(f"[Produto] Editado: {produto}")
        return pb2.ProdutoResponse(sucesso=True, mensagem="Produto editado com sucesso.", produto=produto)

    def Listar(self, request, context):
        lista = list(produtos.values())
        print(f"[Produto] Listar: {len(lista)} produto(s)")
        return pb2.ListarProdutosResponse(produtos=lista)

    def Excluir(self, request, context):
        if request.id not in produtos:
            return pb2.StatusResponse(sucesso=False, mensagem=f"Produto {request.id} não encontrado.")
        del produtos[request.id]
        print(f"[Produto] Excluído id={request.id}")
        return pb2.StatusResponse(sucesso=True, mensagem=f"Produto {request.id} excluído com sucesso.")

# ====================================================
# Inicialização do servidor
# ====================================================
def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    pb2_grpc.add_UsuarioServiceServicer_to_server(UsuarioServiceServicer(), server)
    pb2_grpc.add_ProdutoServiceServicer_to_server(ProdutoServiceServicer(), server)
    server.add_insecure_port('[::]:50051')
    server.start()
    print("=== Servidor gRPC rodando na porta 50051 ===")
    print("Serviços: UsuarioService, ProdutoService")
    server.wait_for_termination()

if __name__ == '__main__':
    serve()
