def escolher_opcoes():
    tamanho_bloco = int(input("Informe o tamanho do bloco (em bytes): "))

    modo = input("Selecione o modo de armazenamento:\n"
                 "1) Registro de tamanho fixo\n"
                 "2) Registro de tamanho variável\n"
                 "Opção: ")

    espalhar = False
    if modo == "2":
        submodo = input("Escolha:\n"
                        "a) Contíguos\n"
                        "b) Espalhados\n"
                        "Opção: ").lower()
        espalhar = submodo == "b"

    return tamanho_bloco, modo, espalhar