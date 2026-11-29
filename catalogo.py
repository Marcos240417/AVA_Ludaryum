from models import Jogo, Projeto, Usuario


class CatalogoLudarium:
    """Gerencia usuários e projetos (agregação/composição no domínio Ludarium)."""

    def __init__(self, nome_plataforma: str = "Ludarium"):
        self._nome_plataforma = nome_plataforma
        self._usuarios: dict[str, Usuario] = {}
        self._projetos: dict[str, Projeto] = {}

    @property
    def nome_plataforma(self) -> str:
        return self._nome_plataforma

    def cadastrar_usuario(self, id_usuario: str, nome: str, email: str, senha: str) -> Usuario:
        if id_usuario in self._usuarios:
            raise ValueError(f"Já existe usuário com ID '{id_usuario}'.")
        usuario = Usuario(id_usuario, nome, email, senha)
        self._usuarios[id_usuario] = usuario
        return usuario

    def autenticar_usuario(self, id_usuario: str, senha: str) -> Usuario:
        usuario = self._usuarios.get(id_usuario)
        if not usuario or not usuario.autenticar(senha):
            raise ValueError("Credenciais inválidas para autenticação.")
        return usuario

    def publicar_jogo(
        self,
        id_autor: str,
        senha_autor: str,
        codigo_projeto: str,
        titulo: str,
        descricao: str,
        genero: str,
        plataforma: str,
    ) -> Jogo:
        autor = self.autenticar_usuario(id_autor, senha_autor)
        if codigo_projeto in self._projetos:
            raise ValueError(f"Já existe projeto com código '{codigo_projeto}'.")
        jogo = Jogo(codigo_projeto, titulo, descricao, autor, genero, plataforma)
        self._projetos[codigo_projeto] = jogo
        return jogo

    def avaliar_projeto(self, codigo_projeto: str, nota: float) -> Projeto:
        projeto = self._projetos.get(codigo_projeto)
        if not projeto:
            raise ValueError(f"Projeto '{codigo_projeto}' não encontrado.")
        projeto.adicionar_avaliacao(nota)
        return projeto

    def listar_projetos(self) -> list[Projeto]:
        return list(self._projetos.values())

    def listar_usuarios(self) -> list[Usuario]:
        return list(self._usuarios.values())