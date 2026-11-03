
import secrets
import string


def generate_password(
    length=16,
    include_uppercase=True,
    include_lowercase=True,
    include_digits=True,
    include_symbols=True
):
    """
    Gera uma senha aleatória e segura conforme as opções escolhidas.
    """

    # Validar o tamanho da senha
    if not isinstance(length, int) or isinstance(length, bool):
        raise TypeError("O tamanho deve ser um número inteiro.")

    if not 8 <= length <= 64:
        raise ValueError("O tamanho deve estar entre 8 e 64 caracteres.")

    # Definir os grupos de caracteres disponíveis
    character_groups = []

    if include_uppercase:
        character_groups.append(string.ascii_uppercase)

    if include_lowercase:
        character_groups.append(string.ascii_lowercase)

    if include_digits:
        character_groups.append(string.digits)

    if include_symbols:
        character_groups.append(string.punctuation)

    # Verificar se alguma categoria foi selecionada
    if not character_groups:
        raise ValueError("Selecione pelo menos uma categoria de caracteres.")

    # Unir todos os grupos em um único conjunto
    all_characters = "".join(character_groups)

    # Garantir pelo menos um caractere de cada categoria selecionada
    password_characters = [
        secrets.choice(group)
        for group in character_groups
    ]

    # Preencher o restante da senha
    remaining_length = length - len(password_characters)

    for _ in range(remaining_length):
        password_characters.append(
            secrets.choice(all_characters)
        )

    # Embaralhar os caracteres de forma segura
    secrets.SystemRandom().shuffle(password_characters)

    # Transformar a lista em uma string
    return "".join(password_characters)


def evaluate_password(password):
    """
    Avalia a força de uma senha com base no comprimento
    e na diversidade de caracteres.
    """

    if not isinstance(password, str):
        raise TypeError("A senha deve ser um texto.")

    if not password:
        return {
            "level": "Fraca",
            "score": 0,
            "max_score": 7,
            "details": ["A senha está vazia."]
        }

    # Identificar as categorias presentes na senha
    categories = {
        "Maiúsculas": any(c in string.ascii_uppercase for c in password),
        "Minúsculas": any(c in string.ascii_lowercase for c in password),
        "Números": any(c in string.digits for c in password),
        "Símbolos": any(c in string.punctuation for c in password)
    }

    # Pontuação baseada no comprimento
    if len(password) < 8:
        length_score = 0
        length_description = "Comprimento abaixo de 8 caracteres."
    elif len(password) < 12:
        length_score = 1
        length_description = "Comprimento entre 8 e 11 caracteres."
    elif len(password) < 16:
        length_score = 2
        length_description = "Bom comprimento: entre 12 e 15 caracteres."
    else:
        length_score = 3
        length_description = "Ótimo comprimento: 16 ou mais caracteres."

    # Contar as categorias presentes
    category_score = sum(categories.values())

    # Calcular pontuação total
    score = length_score + category_score

    # Classificar a senha
    if score <= 2:
        level = "Fraca"
    elif score <= 5:
        level = "Média"
    else:
        level = "Forte"

    # Construir explicação da avaliação
    details = [length_description]

    for category, included in categories.items():
        if included:
            details.append(f"Inclui {category.lower()}.")
        else:
            details.append(f"Não inclui {category.lower()}.")

    return {
        "level": level,
        "score": score,
        "max_score": 7,
        "details": details
    }
