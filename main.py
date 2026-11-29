from catalogo import CatalogoLudarium


def ler_float(mensagem: str) -> float:
    while True:
        try:
            return float(input(mensagem).replace(",", "."))
        except ValueError:
            print("Entrada numérica inválida. Tente novamente.")


def exibir_menu() -> None:
    print("\n=== LUDARIUM - CLI (2ª VA) ===")
    print("1. Cadastrar usuário")
    print("2. Publicar jogo")
    print("3. Avaliar projeto")
    print("4. Listar projetos")
    print("5. Listar usuários")
    print("0. Sair")


def main() -> None:
    catalogo = CatalogoLudarium("Ludarium")

    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ").strip()

        try:
            if opcao == "1":
                id_u = input("ID do usuário: ").strip()
                nome = input("Nome: ").strip()
                email = input("E-mail: ").strip()
                senha = input("Senha (mín. 6 caracteres): ").strip()
                u = catalogo.cadastrar_usuario(id_u, nome, email, senha)
                print(f"Usuário cadastrado com sucesso: {u}")

            elif opcao == "2":
                id_autor = input("ID do autor: ").strip()
                senha = input("Senha do autor: ").strip()
                codigo = input("Código do jogo: ").strip()
                titulo = input("Título do jogo: ").strip()
                descricao = input("Descrição (mín. 10 caracteres): ").strip()
                genero = input("Gênero: ").strip()
                plataforma = input("Plataforma: ").strip()
                jogo = catalogo.publicar_jogo(
                    id_autor, senha, codigo, titulo, descricao, genero, plataforma
                )
                print("Jogo publicado:", jogo.exibir_detalhes())

            elif opcao == "3":
                codigo = input("Código do projeto a avaliar: ").strip()
                nota = ler_float("Nota (0.0 a 5.0): ")
                proj = catalogo.avaliar_projeto(codigo, nota)
                print("Avaliação registrada:", proj.exibir_detalhes())

            elif opcao == "4":
                projetos = catalogo.listar_projetos()
                if not projetos:
                    print("Nenhum projeto cadastrado.")
                else:
                    for p in projetos:
                        print("-", p.exibir_detalhes())

            elif opcao == "5":
                usuarios = catalogo.listar_usuarios()
                if not usuarios:
                    print("Nenhum usuário cadastrado.")
                else:
                    for u in usuarios:
                        print("-", u)

            elif opcao == "0":
                print("Encerrando o Ludarium CLI...")
                break

            else:
                print("Opção inválida.")

        except ValueError as erro:
            print(f"Erro de validação: {erro}")


if __name__ == "__main__":
    main()