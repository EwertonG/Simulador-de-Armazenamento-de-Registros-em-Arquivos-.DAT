def escolher_opcoes():
    tamanho_bloco = int(input("Informe o tamanho do bloco (em bytes): "))

    opcao = input(
        "Selecione o modo de armazenamento:\n"
        "1) Registro de tamanho fixo\n"
        "2) Registro de tamanho variável\n"
        "Opção: "
    )

    if opcao == "1":
        modo = "fixo"
        espalhar = False
    elif opcao == "2":
        modo = "variavel"
        submodo = input(
            "Escolha:\n"
            "a) Contíguos\n"
            "b) Espalhados\n"
            "Opção: "
        ).lower()
        espalhar = submodo == "b"
    else:
        print("Opção inválida!")
        return escolher_opcoes()

    return tamanho_bloco, modo, espalhar