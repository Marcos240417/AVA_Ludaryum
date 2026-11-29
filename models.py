class Usuario:
    """Representa um criador ou jogador cadastrado no Ludarium."""

    def __init__(self, id_usuario: str, nome: str, email: str, senha: str):
        self._id = id_usuario
        self._nome = ""
        self._email = ""
        self.__senha = ""
        self.nome = nome
        self.email = email
        self.senha = senha

    @property
    def id_usuario(self) -> str:
        return self._id

    @property
    def nome(self) -> str:
        return self._nome

    @nome.setter
    def nome(self, valor: str) -> None:
        valor_limpo = valor.strip()
        if len(valor_limpo) < 2:
            raise ValueError("O nome deve ter pelo menos 2 caracteres.")
        self._nome = valor_limpo

    @property
    def email(self) -> str:
        return self._email

    @email.setter
    def email(self, valor: str) -> None:
        valor_limpo = valor.strip().lower()
        if "@" not in valor_limpo or "." not in valor_limpo.split("@")[-1]:
            raise ValueError("E-mail inválido.")
        self._email = valor_limpo

    @property
    def senha(self) -> str:
        return "********"

    @senha.setter
    def senha(self, valor: str) -> None:
        if len(valor) < 6:
            raise ValueError("A senha deve ter pelo menos 6 caracteres.")
        self.__senha = valor

    def autenticar(self, senha_informada: str) -> bool:
        return self.__senha == senha_informada

    def __str__(self) -> str:
        return f"{self._nome} ({self._email}) [ID: {self._id}]"


class Projeto:
    """Superclasse base para projetos publicados no Ludarium."""

    def __init__(self, codigo: str, titulo: str, descricao: str, autor: Usuario):
        self._codigo = codigo
        self._titulo = ""
        self._descricao = ""
        self._autor = autor  # Associação com Usuario
        self._avaliacoes: list[float] = []
        self.titulo = titulo
        self.descricao = descricao

    @property
    def codigo(self) -> str:
        return self._codigo

    @property
    def titulo(self) -> str:
        return self._titulo

    @titulo.setter
    def titulo(self, valor: str) -> None:
        if not valor.strip():
            raise ValueError("O título do projeto não pode ser vazio.")
        self._titulo = valor.strip()

    @property
    def descricao(self) -> str:
        return self._descricao

    @descricao.setter
    def descricao(self, valor: str) -> None:
        if len(valor.strip()) < 10:
            raise ValueError("A descrição deve ter pelo menos 10 caracteres.")
        self._descricao = valor.strip()

    @property
    def autor(self) -> Usuario:
        return self._autor

    @property
    def media_avaliacoes(self) -> float:
        if not self._avaliacoes:
            return 0.0
        return round(sum(self._avaliacoes) / len(self._avaliacoes), 2)

    def adicionar_avaliacao(self, nota: float) -> None:
        if not (0.0 <= nota <= 5.0):
            raise ValueError("A nota deve estar entre 0.0 e 5.0.")
        self._avaliacoes.append(float(nota))

    def calcular_relevancia(self) -> float:
        """Calcula índice de relevância padrão do projeto."""
        return round(self.media_avaliacoes * len(self._avaliacoes), 2)

    def exibir_detalhes(self) -> str:
        return (
            f"[{self._codigo}] {self._titulo} | Autor: {self._autor.nome} | "
            f"Média: {self.media_avaliacoes}/5.0 ({len(self._avaliacoes)} avaliações) | "
            f"Relevância: {self.calcular_relevancia()}"
        )


class Jogo(Projeto):
    """Subclasse especializada de Projeto para jogos no Ludarium."""

    def __init__(
        self,
        codigo: str,
        titulo: str,
        descricao: str,
        autor: Usuario,
        genero: str,
        plataforma: str,
    ):
        super().__init__(codigo, titulo, descricao, autor)
        self._genero = ""
        self._plataforma = ""
        self.genero = genero
        self.plataforma = plataforma

    @property
    def genero(self) -> str:
        return self._genero

    @genero.setter
    def genero(self, valor: str) -> None:
        if not valor.strip():
            raise ValueError("O gênero do jogo é obrigatório.")
        self._genero = valor.strip()

    @property
    def plataforma(self) -> str:
        return self._plataforma

    @plataforma.setter
    def plataforma(self, valor: str) -> None:
        if not valor.strip():
            raise ValueError("A plataforma do jogo é obrigatória.")
        self._plataforma = valor.strip()

    # Polimorfismo: sobrescreve calcular_relevancia() da superclasse Projeto
    def calcular_relevancia(self) -> float:
        base = super().calcular_relevancia()
        return round(base * 1.25, 2)

    # Polimorfismo: especializa exibir_detalhes() com gênero e plataforma
    def exibir_detalhes(self) -> str:
        base_str = super().exibir_detalhes()
        return f"{base_str} | Gênero: {self._genero} | Plataforma: {self._plataforma}"