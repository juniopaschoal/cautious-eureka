# Sorteio Relâmpago

Sorteie um ou mais nomes pelo terminal, sem repetição. Basta ter o Python 3.6 ou mais recente.

## Como usar

Na pasta do projeto, rode o comando abaixo para escolher uma pessoa.

```sh
python3 sorteio.py Ana Bruno "Maria Clara"
```

Para sortear duas pessoas, use `-n 2`.

```sh
python3 sorteio.py -n 2 Ana Bruno "Maria Clara"
```

Um resultado possível é

```text
1. Maria Clara
2. Ana
```

Use aspas para nomes compostos. O programa considera `Ana` e `ANA` a mesma pessoa. Se houver duas pessoas com o mesmo nome, inclua o sobrenome de cada uma.

## Testes

Para executar os seis testes, rode o comando abaixo na pasta do projeto.

```sh
python3 -m unittest -v
```
