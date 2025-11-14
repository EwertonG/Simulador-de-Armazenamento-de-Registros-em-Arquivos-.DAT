from gerador import gerar_registro
from armazenamento import armazenar
from estatisticas import estatisticas
from opcoes import escolher_opcoes
import os

def main():
    qtd = int(input("Quantos registros deseja gerar? "))
    tamanho_bloco, modo, espalhar = escolher_opcoes()

    modo = "fixo" if modo == "1" else "variavel"

    # gerar registros
    registros = [gerar_registro() for _ in range(qtd)]

    # armazenar os registros em blocos
    blocos = armazenar(registros, tamanho_bloco, modo, espalhar)

    caminho = os.path.join(os.path.dirname(__file__), "alunos.dat")

    with open(caminho, "wb") as f:
        for bloco in blocos:
            f.write(bloco)


    ocup, perc, eficiencia, parcial = estatisticas(blocos, tamanho_bloco)

    print("\n===== RESULTADOS =====")
    for i, (oc, pc) in enumerate(zip(ocup, perc), start=1):
        print(f"Bloco {i}: {oc} bytes ({pc:.2f}%)")

    print("\nTotal de blocos:", len(blocos))
    print("Blocos parcialmente usados:", parcial)
    print(f"Eficiência total: {eficiencia:.2f}%")

    print(f"\nArquivo gerado em:\n{caminho}")

main()