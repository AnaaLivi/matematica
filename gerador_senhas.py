import random
import string

def gerar_senha_segura(comprimento=16):
    print("--- GERADOR DE SENHAS SEGURAS (Matemática & Programação) ---")
    
    # Definindo os conjuntos de caracteres (Entropia e Análise Combinatória)
    leiras_minusculas = string.ascii_lowercase
    letras_maiusculas = string.ascii_uppercase
    digitos = string.digits
    simbolos = "!@#$%^&*()_+-=[]{}|;:,.<>?"
    
    # Garantindo que a senha terá pelo menos um caractere de cada tipo
    senha = [
        random.choice(leiras_minusculas),
        random.choice(letras_maiusculas),
        random.choice(digitos),
        random.choice(simbolos)
    ]
    
    # Unindo todos os caracteres possíveis para preencher o restante da senha
    todos_caracteres = leiras_minusculas + letras_maiusculas + digitos + simbolos
    
    # Preenchendo o restante do comprimento solicitado
    for _ in range(comprimento - 4):
        senha.append(random.choice(todos_caracteres))
    
    # Embaralhando a lista matematicamente (Permutação) para que as posições sejam aleatórias
    random.shuffle(senha)
    
    # Transformando a lista em uma string única
    senha_final = "".join(senha)
    return senha_final

# Executando o programa
if __name__ == "__main__":
    tamanho = 16 # Um tamanho de 16 caracteres aumenta exponencialmente as combinações possíveis!
    senha_gerada = gerar_senha_segura(tamanho)
    
    print(f"\nSua senha segura gerada é: {senha_gerada}")
    print(f"Comprimento da senha: {tamanho} caracteres.")
    print("Segurança garantida através de alta entropia matemática!")