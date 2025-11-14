from gerador import (
    tamanho_registro_fixo, tamanho_variavel,
    formatar_fixo, formatar_variavel
)

def armazenar(registros, tamanho_bloco, modo, espalhar):
    blocos = []
    bloco_atual = bytearray()
    usado = 0

    for reg in registros:
        if modo == "fixo":
            dado = formatar_fixo(reg)
            tam = tamanho_registro_fixo()
        else:
            dado = formatar_variavel(reg)
            tam = tamanho_variavel(reg)

        # FIXO — nunca quebra
        if modo == "fixo":
            if usado + tam > tamanho_bloco:
                blocos.append(bloco_atual)
                bloco_atual = bytearray()
                usado = 0

            bloco_atual.extend(dado)
            usado += tam
            continue

        # VARIÁVEL — sem espalhamento
        if not espalhar:
            if usado + tam > tamanho_bloco:
                blocos.append(bloco_atual)
                bloco_atual = bytearray()
                usado = 0

            bloco_atual.extend(dado)
            usado += tam
            continue

        # VARIÁVEL — com espalhamento
        restante = tamanho_bloco - usado
        if tam <= restante:
            bloco_atual.extend(dado)
            usado += tam
        else:
            bloco_atual.extend(dado[:restante])
            blocos.append(bloco_atual)

            bloco_atual = bytearray()
            bloco_atual.extend(dado[restante:])
            usado = len(dado[restante:])

    blocos.append(bloco_atual)
    return blocos