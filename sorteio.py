"""Sorteie nomes sem repetição pelo terminal."""

import argparse
from random import SystemRandom


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("nomes", nargs="+", help="participantes do sorteio")
    parser.add_argument("-n", "--quantidade", type=int, default=1,
                        help="quantidade de pessoas a sortear (padrão: 1)")
    args = parser.parse_args()

    participantes = {}
    for nome in args.nomes:
        nome = nome.strip()
        if not nome:
            parser.error("Informe um nome válido para cada participante.")
        participantes.setdefault(nome.casefold(), nome)

    if not 1 <= args.quantidade <= len(participantes):
        parser.error(f"Escolha de 1 a {len(participantes)} participante(s).")

    resultado = SystemRandom().sample(list(participantes.values()), args.quantidade)
    for posicao, nome in enumerate(resultado, start=1):
        print(f"{posicao}. {nome}")


if __name__ == "__main__":
    main()
