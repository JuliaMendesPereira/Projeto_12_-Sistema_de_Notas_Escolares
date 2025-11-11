alunos = {}  # Dicionário para armazenar os alunos e suas notas

while True:
    print("\n===== SISTEMA DE NOTAS ESCOLARES =====")
    print("1 - Cadastrar aluno e notas")
    print("2 - Listar alunos e médias")
    print("3 - Consultar aluno específico")
    print("4 - Sair")

    opcao = input("Escolha uma opção: ")

    # --- Cadastrar aluno ---
    if opcao == "1":
        nome = input("Nome do aluno: ").strip().title()
        try:
            nota1 = float(input("Digite a 1ª nota: "))
            nota2 = float(input("Digite a 2ª nota: "))
            nota3 = float(input("Digite a 3ª nota: "))
            
            media = (nota1 + nota2 + nota3) / 3
            situacao = "Aprovado" if media >= 7 else "Reprovado"

            alunos[nome] = {
                "nota1": nota1,
                "nota2": nota2,
                "nota3": nota3,
                "media": media,
                "situacao": situacao
            }

            print(f"✅ Aluno '{nome}' cadastrado com média {media:.2f} — {situacao}.")
        except ValueError:
            print("⚠️ Digite valores numéricos válidos para as notas.")

    # --- Listar todos os alunos ---
    elif opcao == "2":
        if len(alunos) == 0:
            print("📚 Nenhum aluno cadastrado.")
        else:
            print("\n📋 LISTA DE ALUNOS:")
            print("-" * 45)
            for nome, dados in alunos.items():
                print(f"Aluno: {nome}")
                print(f"Média: {dados['media']:.2f}")
                print(f"Situação: {dados['situacao']}")
                print("-" * 45)

    # --- Consultar aluno específico ---
    elif opcao == "3":
        if len(alunos) == 0:
            print("📚 Nenhum aluno cadastrado.")
        else:
            nome = input("Digite o nome do aluno: ").strip().title()
            if nome in alunos:
                dados = alunos[nome]
                print(f"\n🎓 Dados de {nome}:")
                print(f"Nota 1: {dados['nota1']}")
                print(f"Nota 2: {dados['nota2']}")
                print(f"Nota 3: {dados['nota3']}")
                print(f"Média: {dados['media']:.2f}")
                print(f"Situação: {dados['situacao']}")
            else:
                print("❌ Aluno não encontrado.")

    # --- Encerrar o sistema ---
    elif opcao == "4":
        print("👋 Encerrando o sistema de notas. Até logo!")
        break

    else:
        print("⚠️ Opção inválida. Tente novamente.")