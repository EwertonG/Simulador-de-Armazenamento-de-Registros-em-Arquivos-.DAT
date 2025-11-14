def estatisticas(blocos, tamanho_bloco):
    ocupacoes = [len(b) for b in blocos]
    total_blocos = len(blocos)
    percentuais = [(oc / tamanho_bloco) * 100 for oc in ocupacoes]

    eficiencia = (
        sum(ocupacoes) / (total_blocos * tamanho_bloco) * 100
    )

    parcialmente = sum(1 for oc in ocupacoes if oc < tamanho_bloco)

    return ocupacoes, percentuais, eficiencia, parcialmente