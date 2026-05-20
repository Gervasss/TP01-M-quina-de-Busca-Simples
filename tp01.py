import string


# -------------------------------------------------------
# Remove pontuacao e padroniza o texto
# -------------------------------------------------------
def normaliza_texto(texto: str):
    texto = texto.lower().strip()

    for pontuacao in string.punctuation:
        texto = texto.replace(pontuacao, " ")

    return " ".join(texto.split())


# -------------------------------------------------------
# Recebe uma string e computa seus ngramas
# -------------------------------------------------------
def computa_ngrama(texto: str, n: int):
    """
        - Use um for para percorrer a string do texto numa janela de tamanho n
        - Armazene os tokens na lista ngrama
    """
    ngrama = []

    texto = normaliza_texto(texto)

    if len(texto) < n:
        return [texto] if texto else []

    for i in range(len(texto) - n + 1):
        token = texto[i:i + n]
        ngrama.append(token)

    # Retorne a lista de n-gramas processados
    return ngrama


# -------------------------------------------------------
# Recebe duas listas de ngramas e calcula o
# coeficiente de Jaccard entre eles
# --------------------------------------------------------
def jaccard(ngrama1: list, ngrama2):
    """
        - Python oferece uma estrutura chamada set() para operar com conjuntos;
        - Pesquise como realizar operacoes como intersecao e uniao usando set();
        - E bem pratico!
    """
    ngrama1 = set(ngrama1)
    ngrama2 = set(ngrama2)

    uniao = ngrama1.union(ngrama2)

    if len(uniao) == 0:
        return 0

    intersecao = ngrama1.intersection(ngrama2)
    resultado = len(intersecao) / len(uniao)

    return resultado


# -------------------------------------------------------
# Calcula a similaridade entre duas strings usando o jaccard
# -------------------------------------------------------
def computa_similaridade(texto1: str, texto2: str):
    """
        - Usando as funcoes que foram implementadas para calcular a
        similaridade entre duas strings
        - O valor de n e um parametro que precisa ser definido
        - A depender da aplicacao o valor de n muda
    """
    n = 3
    ngrama1 = computa_ngrama(texto1, n)
    ngrama2 = computa_ngrama(texto2, n)

    return jaccard(ngrama1, ngrama2)


def main():
    n = 3

    # Arquivo com lista de enderecos
    try:
        with open("enderecos.list", encoding="utf-8") as arquivo:
            lista_de_endereco = [
                endereco.strip()
                for endereco in arquivo
                if endereco.strip()
            ]
    except FileNotFoundError:
        print("Arquivo enderecos.list nao encontrado.")
        return

   

    # Base de dados
    db = []
    for endereco in lista_de_endereco:
        ngrama = computa_ngrama(endereco, n)
        db.append((endereco, ngrama))

    endereco_input = ""
    while endereco_input != "-1":
        # Receba o input do usuario
        endereco_input = input("Digite um endereco... (ou digite -1 para encerrar) \n")

        if endereco_input == "-1":
            break

        """
            - Compute os ngramas e compare com todo mundo da base de dados
            - Retorne pra o usuario aquele com maior similaridade
        """
        ngrama_input = computa_ngrama(endereco_input, n)

        melhor_endereco = ""
        melhor_similaridade = -1

        for endereco, ngrama_endereco in db:
            similaridade = jaccard(ngrama_input, ngrama_endereco)

            if similaridade > melhor_similaridade:
                melhor_similaridade = similaridade
                melhor_endereco = endereco

        resultado = (
            f"Endereco mais proximo: {melhor_endereco}\n"
            f"Similaridade Jaccard: {melhor_similaridade:.4f}"
        )
        print(resultado)

    print("Busca encerrada!")


if __name__ == "__main__":
    main()
