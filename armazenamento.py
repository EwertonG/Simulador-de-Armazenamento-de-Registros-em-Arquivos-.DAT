from gerador import (
    formatar_fixo, formatar_variavel,
    tamanho_registro_fixo, tamanho_variavel
)

def inserir(reg, blocos, indice, livres, tamanho_bloco, modo, espalhar):
    if modo == "fixo":
        dado = formatar_fixo(reg)
        tam = tamanho_registro_fixo()
    else:
        dado = formatar_variavel(reg)
        tam = tamanho_variavel(reg)

    for i, (b, offset, livre) in enumerate(livres):
        if livre >= tam:
            blocos[b][offset:offset+tam] = dado
            indice[reg["matricula"]] = (b, offset, tam)
            livres.pop(i)
            return

    for i, bloco in enumerate(blocos):
        if len(bloco) + tam <= tamanho_bloco:
            offset = len(bloco)
            bloco.extend(dado)
            indice[reg["matricula"]] = (i, offset, tam)
            return

    blocos.append(bytearray(dado))
    indice[reg["matricula"]] = (len(blocos)-1, 0, tam)

def excluir(matricula, blocos, indice, livres):
    if matricula not in indice:
        return

    b, offset, tam = indice.pop(matricula)
    blocos[b][offset:offset+1] = b"*"
    livres.append((b, offset, tam))

def editar(matricula, novo_reg, blocos, indice, livres, tamanho_bloco, modo, espalhar):
    excluir(matricula, blocos, indice, livres)
    inserir(novo_reg, blocos, indice, livres, tamanho_bloco, modo, espalhar)

def reorganizar(blocos, indice, tamanho_bloco):
    novos_blocos = []
    novo_indice = {}
    bloco_atual = bytearray()

    for mat, (b, offset, tam) in indice.items():
        dado = blocos[b][offset:offset+tam]
        if len(bloco_atual) + tam > tamanho_bloco:
            novos_blocos.append(bloco_atual)
            bloco_atual = bytearray()

        novo_offset = len(bloco_atual)
        bloco_atual.extend(dado)
        novo_indice[mat] = (len(novos_blocos), novo_offset, tam)

    if bloco_atual:
        novos_blocos.append(bloco_atual)

    return novos_blocos, novo_indice