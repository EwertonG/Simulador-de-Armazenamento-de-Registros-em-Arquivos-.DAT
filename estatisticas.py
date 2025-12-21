def estatisticas(blocos, tamanho_bloco):
    ocupacoes = [len(b) for b in blocos]
    total = len(blocos)
    eficiencia = sum(ocupacoes) / (total * tamanho_bloco) * 100
    media = sum(ocupacoes) / total / tamanho_bloco * 100

    return {
        "blocos": total,
        "ocupacao_media": round(media, 2),
        "eficiencia": round(eficiencia, 2)
    }
