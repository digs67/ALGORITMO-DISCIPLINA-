def exibir_menu() -> None:
    """Exibe o menu principal atualizado do SIGA-Python (Etapas 1 e 2)."""
    print("\nSIGA-PYTHON")
    print("1 - Cadastrar estudante")
    print("2 - Listar estudantes")
    print("3 - Registrar notas")
    print("4 - Consultar desempenho individual")
    print("5 - Consultar resumo da turma")
    print("6 - Alterar cadastro")
    print("7 - Excluir estudante")
    print("8 - Visualizar matriz de notas")
    print("9 - Consultar análise estatística")
    print("10 - Consultar ranking acadêmico")
    print("11 - Realizar busca recursiva")
    print("12 - Consultar média por recursividade")
    print("13 - Gerar relatório consolidado")
    print("0 - Encerrar aplicação")


def ler_float_intervalo(mensagem: str, minimo: float, maximo: float) -> float:
    """Lê e valida um número real dentro do intervalo [minimo, maximo]."""
    while True:
        entrada = input(mensagem).strip().replace(",", ".")
        try:
            valor = float(entrada)
            if minimo <= valor <= maximo:
                return valor
            print(f"Erro: informe um valor entre {minimo:.1f} e {maximo:.1f}.")
        except ValueError:
            print("Erro: digite um número válido.")


def ler_inteiro_positivo(mensagem: str) -> int:
    """Lê e valida um número inteiro estritamente positivo (> 0)."""
    while True:
        entrada = input(mensagem).strip()
        try:
            valor = int(entrada)
            if valor > 0:
                return valor
            print("Erro: o valor deve ser um número inteiro positivo.")
        except ValueError:
            print("Erro: digite um número inteiro válido.")


def ler_texto_obrigatorio(mensagem: str, mensagem_erro: str) -> str:
    """Lê uma string não vazia após remoção de espaços nas extremidades."""
    while True:
        texto = input(mensagem).strip()
        if texto:
            return texto
        print(mensagem_erro)


def buscar_estudante(estudantes: list[dict], matricula: str) -> dict | None:
    """Busca um estudante pela matrícula de forma iterativa."""
    matricula_limpa = matricula.strip()
    for estudante in estudantes:
        if estudante["matricula"] == matricula_limpa:
            return estudante
    return None


def possui_tres_notas(estudante: dict) -> bool:
    """Verifica se o estudante possui exatamente três notas válidas registradas."""
    notas = estudante.get("notas", [])
    return len(notas) == 3 and all(nota is not None for nota in notas)


def calcular_media(notas: list[float]) -> float:
    """Calcula a média aritmética simples das três notas sem arredondamento prévio."""
    return (notas[0] + notas[1] + notas[2]) / 3


def classificar_situacao(media: float) -> str:
    """Classifica a situação acadêmica a partir da média bruta."""
    if media >= 7.0:
        return "APROVADO"
    elif media >= 5.0:
        return "RECUPERACAO"
    else:
        return "REPROVADO"


def cadastrar_estudante(estudantes: list[dict]) -> None:
    """Cadastra um novo estudante garantindo matrícula única e campos obrigatórios."""
    print("\n--- CADASTRO DE ESTUDANTE ---")
    while True:
        matricula = ler_texto_obrigatorio(
            "Número de matrícula: ",
            "Erro: a matrícula não pode estar vazia.",
        )
        if buscar_estudante(estudantes, matricula) is not None:
            print("Erro: já existe um estudante cadastrado com essa matrícula.")
            continue
        break

    nome = ler_texto_obrigatorio(
        "Nome completo: ",
        "Erro: o nome do estudante não pode estar vazio.",
    )
    idade = ler_inteiro_positivo("Idade: ")
    turma = ler_texto_obrigatorio(
        "Nome da turma: ",
        "Erro: o nome da turma é obrigatório.",
    )

    estudante = {
        "matricula": matricula,
        "nome": nome,
        "idade": idade,
        "turma": turma,
        "notas": [None, None, None],
    }
    estudantes.append(estudante)
    print("Estudante cadastrado com sucesso!")


def listar_estudantes(estudantes: list[dict]) -> None:
    """Exibe todos os estudantes cadastrados na ordem de registro."""
    print("\n--- LISTA DE ESTUDANTES ---")
    if not estudantes:
        print("Não há estudantes cadastrados.")
        return

    for idx, est in enumerate(estudantes, start=1):
        print(
            f"{idx}. Matrícula: {est['matricula']} | "
            f"Nome: {est['nome']} | "
            f"Idade: {est['idade']} | "
            f"Turma: {est['turma']}"
        )


def registrar_notas(estudantes: list[dict]) -> None:
    """Registra ou atualiza (mediante confirmação) três notas entre 0.0 e 10.0."""
    print("\n--- REGISTRO DE NOTAS ---")
    if not estudantes:
        print("Não há estudantes cadastrados para registrar notas.")
        return

    matricula = input("Informe a matrícula do estudante: ").strip()
    estudante = buscar_estudante(estudantes, matricula)
    if estudante is None:
        print("Estudante não encontrado para a matrícula informada.")
        return

    if possui_tres_notas(estudante):
        confirmacao = (
            input("Este estudante já possui notas registradas. Deseja atualizá-las? (s/n): ")
            .strip()
            .lower()
        )
        if confirmacao not in ("s", "sim"):
            print("Atualização cancelada.")
            return

    n1 = ler_float_intervalo("Nota 1 (0.0 a 10.0): ", 0.0, 10.0)
    n2 = ler_float_intervalo("Nota 2 (0.0 a 10.0): ", 0.0, 10.0)
    n3 = ler_float_intervalo("Nota 3 (0.0 a 10.0): ", 0.0, 10.0)

    estudante["notas"] = [n1, n2, n3]
    print("Notas registradas com sucesso!")


def consultar_desempenho(estudantes: list[dict]) -> None:
    """Exibe o boletim individual com notas, média e situação acadêmica."""
    print("\n--- CONSULTA DE DESEMPENHO INDIVIDUAL ---")
    matricula = input("Informe a matrícula do estudante: ").strip()
    estudante = buscar_estudante(estudantes, matricula)

    if estudante is None:
        print("Erro: matrícula não encontrada.")
        return

    if not possui_tres_notas(estudante):
        print("Aviso: este estudante ainda não possui as três notas registradas.")
        return

    media = calcular_media(estudante["notas"])
    situacao = classificar_situacao(media)
    n1, n2, n3 = estudante["notas"]

    print("===============================")
    print("DESEMPENHO ACADÊMICO")
    print("==========")
    print(f"Matrícula: {estudante['matricula']}")
    print(f"Estudante: {estudante['nome']}")
    print(f"Turma: {estudante['turma']}")
    print("===============")
    print(f"Nota 1: {n1:.1f}")
    print(f"Nota 2: {n2:.1f}")
    print(f"Nota 3: {n3:.1f}")
    print(f"Média Final: {media:.2f}")
    print(f"Situação: {situacao}")
    print("===============================")


def resumo_turma(estudantes: list[dict]) -> None:
    """Gera o resumo estatístico básico de uma turma específica."""
    print("\n--- RESUMO GERAL DA TURMA ---")
    turma_alvo = input("Informe o nome da turma: ").strip()
    if not turma_alvo:
        print("Erro: o nome da turma não pode estar vazio.")
        return

    estudantes_turma = [
        est for est in estudantes if est["turma"].lower() == turma_alvo.lower()
    ]
    total_matriculados = len(estudantes_turma)

    if total_matriculados == 0:
        print(f"Nenhum estudante encontrado na turma '{turma_alvo}'.")
        return

    completos = [est for est in estudantes_turma if possui_tres_notas(est)]
    qtd_completos = len(completos)

    aprovados = 0
    recuperacao = 0
    reprovados = 0
    soma_medias = 0.0

    for est in completos:
        media = calcular_media(est["notas"])
        soma_medias += media
        situacao = classificar_situacao(media)
        if situacao == "APROVADO":
            aprovados += 1
        elif situacao == "RECUPERACAO":
            recuperacao += 1
        else:
            reprovados += 1

    print(f"Turma: {turma_alvo}")
    print(f"Total de estudantes cadastrados na turma: {total_matriculados}")
    print(f"Estudantes com avaliações completas: {qtd_completos}")
    print(f"Aprovados: {aprovados}")
    print(f"Em recuperação: {recuperacao}")
    print(f"Reprovados: {reprovados}")

    if qtd_completos > 0:
        media_geral = soma_medias / qtd_completos
        print(f"Média geral (avaliações completas): {media_geral:.1f}")
    else:
        print("Média geral (avaliações completas): N/A (nenhuma avaliação completa)")


def alterar_cadastro(estudantes: list[dict]) -> None:
    """Atualiza nome, idade e turma de um estudante mantendo a matrícula imutável."""
    print("\n--- ALTERAR CADASTRO ---")
    if not estudantes:
        print("Não há estudantes cadastrados.")
        return

    matricula = input("Informe a matrícula do estudante: ").strip()
    estudante = buscar_estudante(estudantes, matricula)
    if estudante is None:
        print("Erro: matrícula não encontrada.")
        return

    print(
        f"Registro atual -> Matrícula: {estudante['matricula']} | "
        f"Nome: {estudante['nome']} | Idade: {estudante['idade']} | Turma: {estudante['turma']}"
    )

    novo_nome = ler_texto_obrigatorio(
        "Novo nome completo: ",
        "Erro: o nome do estudante não pode estar vazio.",
    )
    nova_idade = ler_inteiro_positivo("Nova idade: ")
    nova_turma = ler_texto_obrigatorio(
        "Nova turma: ",
        "Erro: o nome da turma é obrigatório.",
    )

    estudante["nome"] = novo_nome
    estudante["idade"] = nova_idade
    estudante["turma"] = nova_turma
    print("Cadastro atualizado com sucesso! (Matrícula preservada)")


def excluir_estudante(estudantes: list[dict]) -> None:
    """Remove um estudante e suas notas da memória após confirmação explícita."""
    print("\n--- EXCLUIR ESTUDANTE ---")
    if not estudantes:
        print("Não há estudantes cadastrados.")
        return

    matricula = input("Informe a matrícula do estudante a excluir: ").strip()
    for indice, est in enumerate(estudantes):
        if est["matricula"] == matricula:
            confirmacao = (
                input(
                    f"Confirma a exclusão de '{est['nome']}' (Matrícula: {est['matricula']}) "
                    f"e suas avaliações? (s/n): "
                )
                .strip()
                .lower()
            )
            if confirmacao in ("s", "sim"):
                estudantes.pop(indice)
                print("Estudante e registros de avaliação removidos com sucesso.")
            else:
                print("Exclusão cancelada.")
            return

    print("Erro: matrícula não encontrada.")


def construir_matriz_notas(estudantes: list[dict]) -> tuple[list[list[float]], list[str]]:
    """
    Constrói dinamicamente a matriz de notas (linhas = alunos com 3 notas;
    colunas = avaliações 1..3) e a lista auxiliar de matrículas na mesma ordem.
    """
    matriz: list[list[float]] = []
    matriculas: list[str] = []

    for est in estudantes:
        if possui_tres_notas(est):
            n1, n2, n3 = est["notas"]
            matriz.append([float(n1), float(n2), float(n3)])
            matriculas.append(est["matricula"])

    return matriz, matriculas


def visualizar_matriz_notas(estudantes: list[dict]) -> None:
    """Exibe a matriz de notas, matrículas correspondentes e estatísticas por avaliação."""
    print("\n--- MATRIZ DE NOTAS (AVALIAÇÕES COMPLETAS) ---")
    matriz, matriculas = construir_matriz_notas(estudantes)

    if not matriz:
        print("Não há estudantes com as três notas registradas para compor a matriz.")
        return

    print(f"{'Matrícula':<14} | {'Aval. 1':>8} | {'Aval. 2':>8} | {'Aval. 3':>8}")
    print("-" * 49)

    num_linhas = len(matriz)
    num_colunas = 3

    # Percorre linhas e colunas explicitamente com laços for
    for i in range(num_linhas):
        linha_str = f"{matriculas[i]:<14}"
        for j in range(num_colunas):
            linha_str += f" | {matriz[i][j]:>8.1f}"
        print(linha_str)

    print("-" * 49)
    medias_colunas: list[float] = []
    maiores_colunas: list[float] = []
    menores_colunas: list[float] = []

    for j in range(num_colunas):
        soma_col = 0.0
        maior_col = matriz[0][j]
        menor_col = matriz[0][j]
        for i in range(num_linhas):
            val = matriz[i][j]
            soma_col += val
            if val > maior_col:
                maior_col = val
            if val < menor_col:
                menor_col = val
        medias_colunas.append(soma_col / num_linhas)
        maiores_colunas.append(maior_col)
        menores_colunas.append(menor_col)

    print(
        f"{'Média aval.':<14} | {medias_colunas[0]:>8.2f} | "
        f"{medias_colunas[1]:>8.2f} | {medias_colunas[2]:>8.2f}"
    )
    print(
        f"{'Maior nota':<14} | {maiores_colunas[0]:>8.1f} | "
        f"{maiores_colunas[1]:>8.1f} | {maiores_colunas[2]:>8.1f}"
    )
    print(
        f"{'Menor nota':<14} | {menores_colunas[0]:>8.1f} | "
        f"{menores_colunas[1]:>8.1f} | {menores_colunas[2]:>8.1f}"
    )


def consultar_analise_estatistica(estudantes: list[dict]) -> None:
    """Calcula e exibe indicadores estatísticos dos estudantes com 3 notas."""
    print("\n--- ANÁLISE ESTATÍSTICA DO DESEMPENHO ---")
    completos = [est for est in estudantes if possui_tres_notas(est)]
    total_avaliados = len(completos)

    if total_avaliados == 0:
        print(
            "Não é possível gerar os indicadores estatísticos: "
            "nenhum estudante possui avaliações completas."
        )
        return

    medias = [calcular_media(est["notas"]) for est in completos]
    media_geral = sum(medias) / total_avaliados
    maior_media = max(medias)
    menor_media = min(medias)
    desvio_extremos = maior_media - menor_media

    aprovados = 0
    recuperacao = 0
    reprovados = 0

    for media in medias:
        situacao = classificar_situacao(media)
        if situacao == "APROVADO":
            aprovados += 1
        elif situacao == "RECUPERACAO":
            recuperacao += 1
        else:
            reprovados += 1

    taxa_aprovacao = (aprovados / total_avaliados) * 100
    taxa_recuperacao = (recuperacao / total_avaliados) * 100
    taxa_reprovacao = (reprovados / total_avaliados) * 100

    print(f"Estudantes avaliados: {total_avaliados}")
    print(f"Média geral: {media_geral:.2f}")
    print(f"Maior média: {maior_media:.2f}")
    print(f"Menor média: {menor_media:.2f}")
    print(f"Desvio entre extremos: {desvio_extremos:.2f}")
    print(f"Taxa de aprovação: {taxa_aprovacao:.2f}%")
    print(f"Taxa de recuperação: {taxa_recuperacao:.2f}%")
    print(f"Taxa de reprovação: {taxa_reprovacao:.2f}%")


def consultar_ranking_academico(estudantes: list[dict]) -> None:
    """Gera dinamicamente o ranking por média decrescente e desempate alfabético."""
    print("\n--- RANKING ACADÊMICO ---")
    registros_ranking: list[dict] = []

    for est in estudantes:
        if possui_tres_notas(est):
            media = calcular_media(est["notas"])
            registros_ranking.append(
                {
                    "matricula": est["matricula"],
                    "nome": est["nome"],
                    "media": media,
                    "situacao": classificar_situacao(media),
                }
            )

    if not registros_ranking:
        print("Não há estudantes com avaliações completas para gerar o ranking.")
        return

    # Ordena por média decrescente (-item["media"]) e, em empate, por nome em ordem alfabética
    ranking_ordenado = sorted(
        registros_ranking,
        key=lambda item: (-item["media"], item["nome"].lower(), item["matricula"]),
    )

    for pos, item in enumerate(ranking_ordenado, start=1):
        print(
            f"{pos}º | Matrícula: {item['matricula']} | "
            f"Nome: {item['nome']} | Média Final: {item['media']:.2f} | "
            f"Situação: {item['situacao']}"
        )


def buscar_estudante_recursivo(
    estudantes: list[dict], matricula: str, indice: int = 0
) -> dict | None:
    """
    Busca recursiva de estudante pela matrícula sem uso de laços for ou while.
    Retorna o dicionário do estudante ou None se não encontrado.
    """
    # Caso base 1: atingiu o fim da lista sem encontrar
    if indice >= len(estudantes):
        return None

    # Caso base 2: encontrou a matrícula no índice atual
    if estudantes[indice]["matricula"] == matricula:
        return estudantes[indice]

    # Chamada recursiva avançando para o próximo índice
    return buscar_estudante_recursivo(estudantes, matricula, indice + 1)


def executar_busca_recursiva(estudantes: list[dict]) -> None:
    """Executa a busca recursiva e compara seu resultado com a busca convencional."""
    print("\n--- BUSCA RECURSIVA DE ESTUDANTE ---")
    if not estudantes:
        print("Não há estudantes cadastrados.")
        return

    matricula = input("Informe a matrícula a buscar: ").strip()
    resultado_rec = buscar_estudante_recursivo(estudantes, matricula, 0)
    resultado_conv = buscar_estudante(estudantes, matricula)

    if resultado_rec is not None:
        print(
            f"Busca recursiva encontrou -> Matrícula: {resultado_rec['matricula']} | "
            f"Nome: {resultado_rec['nome']} | Turma: {resultado_rec['turma']}"
        )
    else:
        print("Busca recursiva: estudante não encontrado (None).")

    mesmo_resultado = resultado_rec == resultado_conv
    print(f"Comparação com busca convencional: {'Coincidem' if mesmo_resultado else 'Divergem'}")


def somar_medias_recursivo(medias: list[float]) -> float:
    """
    Soma recursivamente os elementos de uma lista de médias.
    Exige lista não vazia ao ser chamada pelo fluxo principal.
    """
    # Caso base: apenas um elemento restante
    if len(medias) == 1:
        return medias[0]

    # Chamada recursiva: primeiro elemento + soma do restante da lista
    return medias[0] + somar_medias_recursivo(medias[1:])


def consultar_media_recursiva(estudantes: list[dict]) -> None:
    """Calcula a média geral usando somar_medias_recursivo() quando há dados."""
    print("\n--- MÉDIA GERAL POR RECURSIVIDADE ---")
    medias = [
        calcular_media(est["notas"])
        for est in estudantes
        if possui_tres_notas(est)
    ]

    # Evita chamada recursiva desnecessária quando não há médias disponíveis
    if not medias:
        print("Não há médias disponíveis (nenhum estudante com três notas registradas).")
        return

    soma_total = somar_medias_recursivo(medias)
    media_geral = soma_total / len(medias)
    print(f"Quantidade de médias consideradas: {len(medias)}")
    print(f"Soma recursiva das médias: {soma_total:.4f}")
    print(f"Média geral: {media_geral:.2f}")


def gerar_relatorio_consolidado(estudantes: list[dict]) -> None:
    """Gera o relatório institucional consolidado com tratamento de ausência de dados."""
    print("\n--- RELATÓRIO FINAL CONSOLIDADO ---")
    total_estudantes = len(estudantes)

    if total_estudantes == 0:
        print("Quantidade de turmas cadastradas: 0")
        print("Quantidade total de estudantes: 0")
        print("Estudantes com avaliações completas: 0 | Pendentes: 0")
        print("Média geral da instituição: N/A (sem dados)")
        print("Situações -> APROVADO: 0 | RECUPERACAO: 0 | REPROVADO: 0")
        print("Maior média final: N/A")
        print("Menor média final: N/A")
        print("Turma com maior média geral: N/A")
        return

    turmas_unicas = {est["turma"].strip() for est in estudantes}
    completos = [est for est in estudantes if possui_tres_notas(est)]
    qtd_completos = len(completos)
    qtd_pendentes = total_estudantes - qtd_completos

    aprovados = 0
    recuperacao = 0
    reprovados = 0

    # Armazena tuplas para facilitar ordenação com desempate por nome
    avaliados_com_media: list[tuple[float, str, dict]] = []
    medias_por_turma: dict[str, list[float]] = {}

    for est in completos:
        media = calcular_media(est["notas"])
        situacao = classificar_situacao(media)
        if situacao == "APROVADO":
            aprovados += 1
        elif situacao == "RECUPERACAO":
            recuperacao += 1
        else:
            reprovados += 1

        avaliados_com_media.append((media, est["nome"].lower(), est))
        turma_key = est["turma"].strip()
        medias_por_turma.setdefault(turma_key, []).append(media)

    print(f"Quantidade de turmas cadastradas: {len(turmas_unicas)}")
    print(f"Quantidade total de estudantes: {total_estudantes}")
    print(
        f"Estudantes com avaliações completas: {qtd_completos} | "
        f"Pendentes: {qtd_pendentes}"
    )

    if qtd_completos > 0:
        medias_gerais = [item[0] for item in avaliados_com_media]
        media_instituicao = somar_medias_recursivo(medias_gerais) / qtd_completos

        # Maior média: maior valor numérico; empate -> menor nome alfabético
        melhor_est = min(
            avaliados_com_media,
            key=lambda item: (-item[0], item[1], item[2]["matricula"]),
        )[2]

        # Menor média: menor valor numérico; empate -> menor nome alfabético
        pior_est = min(
            avaliados_com_media,
            key=lambda item: (item[0], item[1], item[2]["matricula"]),
        )[2]

        # Melhor turma: maior média da turma; empate -> menor nome da turma
        melhor_turma, melhor_media_turma = min(
            (
                (turma, sum(lista_m) / len(lista_m))
                for turma, lista_m in medias_por_turma.items()
            ),
            key=lambda item: (-item[1], item[0].lower()),
        )

        print(f"Média geral da instituição: {media_instituicao:.2f}")
        print(
            f"Situações -> APROVADO: {aprovados} | "
            f"RECUPERACAO: {recuperacao} | REPROVADO: {reprovados}"
        )
        print(
            f"Estudante com maior média final: {melhor_est['nome']} "
            f"(Matrícula: {melhor_est['matricula']}, Média: {calcular_media(melhor_est['notas']):.2f})"
        )
        print(
            f"Estudante com menor média final: {pior_est['nome']} "
            f"(Matrícula: {pior_est['matricula']}, Média: {calcular_media(pior_est['notas']):.2f})"
        )
        print(
            f"Turma com maior média geral: {melhor_turma} "
            f"(Média: {melhor_media_turma:.2f})"
        )
    else:
        print("Média geral da instituição: N/A (nenhuma avaliação completa)")
        print("Situações -> APROVADO: 0 | RECUPERACAO: 0 | REPROVADO: 0")
        print("Estudante com maior média final: N/A")
        print("Estudante com menor média final: N/A")
        print("Turma com maior média geral: N/A")


def main() -> None:
    """Loop principal da aplicação SIGA-Python."""
    estudantes: list[dict] = []

    while True:
        exibir_menu()
        opcao = input("Informe a opção desejada: ").strip()

        match opcao:
            case "1":
                cadastrar_estudante(estudantes)
            case "2":
                listar_estudantes(estudantes)
            case "3":
                registrar_notas(estudantes)
            case "4":
                consultar_desempenho(estudantes)
            case "5":
                resumo_turma(estudantes)
            case "6":
                alterar_cadastro(estudantes)
            case "7":
                excluir_estudante(estudantes)
            case "8":
                visualizar_matriz_notas(estudantes)
            case "9":
                consultar_analise_estatistica(estudantes)
            case "10":
                consultar_ranking_academico(estudantes)
            case "11":
                executar_busca_recursiva(estudantes)
            case "12":
                consultar_media_recursiva(estudantes)
            case "13":
                gerar_relatorio_consolidado(estudantes)
            case "0":
                print("Encerrando o SIGA-Python. Até logo!")
                break
            case _:
                print("Opção inválida! Escolha uma das opções disponíveis no menu.")


if __name__ == "__main__":
    main()
