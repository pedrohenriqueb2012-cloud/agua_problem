import pygame
import random

pygame.init()

# Configurações da janela
LARGURA = 800
ALTURA = 600

tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("agua_problem")

relogio = pygame.time.Clock()

# Cores
VERDE = (40, 200, 70)
CINZA = (70, 70, 70)
BRANCO = (255, 255, 255)
VERMELHO = (220, 40, 40)

# Fontes
fonte_pontuacao = pygame.font.Font(None, 36)
fonte_onda = pygame.font.Font(None, 36)
fonte_game_over = pygame.font.Font(None, 100)
fonte_resultado = pygame.font.Font(None, 42)

# Fundo
fundo = pygame.image.load(
    "imagens/fundo_agua.png"
).convert()

fundo = pygame.transform.scale(
    fundo,
    (LARGURA, ALTURA)
)


# Sprites do Água
agua_parado_direita = pygame.image.load(
    "imagens/agua/agua_parado_direita.png"
).convert_alpha()

agua_parado_esquerda = pygame.image.load(
    "imagens/agua/agua_parado_esquerda.png"
).convert_alpha()

agua_andando_direita = [
    pygame.image.load(
        "imagens/agua/agua_andando_direita_1.png"
    ).convert_alpha(),

    pygame.image.load(
        "imagens/agua/agua_andando_direita_2.png"
    ).convert_alpha()
]

agua_andando_esquerda = [
    pygame.image.load(
        "imagens/agua/agua_andando_esquerda_1.png"
    ).convert_alpha(),

    pygame.image.load(
        "imagens/agua/agua_andando_esquerda_2.png"
    ).convert_alpha()
]

agua_atacando_direita = pygame.image.load(
    "imagens/agua/agua_atacando_direita.png"
).convert_alpha()

agua_atacando_esquerda = pygame.image.load(
    "imagens/agua/agua_atacando_esquerda.png"
).convert_alpha()


# Dimensões dos sprites
LARGURA_AGUA = 70
ALTURA_AGUA = 70

agua_parado_direita = pygame.transform.scale(
    agua_parado_direita,
    (LARGURA_AGUA, ALTURA_AGUA)
)

agua_parado_esquerda = pygame.transform.scale(
    agua_parado_esquerda,
    (LARGURA_AGUA, ALTURA_AGUA)
)

agua_andando_direita = [
    pygame.transform.scale(img, (LARGURA_AGUA, ALTURA_AGUA))
    for img in agua_andando_direita
]

agua_andando_esquerda = [
    pygame.transform.scale(img, (LARGURA_AGUA, ALTURA_AGUA))
    for img in agua_andando_esquerda
]

agua_atacando_direita = pygame.transform.scale(
    agua_atacando_direita,
    (LARGURA_AGUA, ALTURA_AGUA)
)

agua_atacando_esquerda = pygame.transform.scale(
    agua_atacando_esquerda,
    (LARGURA_AGUA, ALTURA_AGUA)
)


# Carregamento dos inimigos
def carregar_inimigo(caminho):

    imagem = pygame.image.load(caminho).convert_alpha()

    largura_original = imagem.get_width()
    altura_original = imagem.get_height()

    escala = min(
        40 / largura_original,
        40 / altura_original
    )

    nova_largura = int(largura_original * escala)
    nova_altura = int(altura_original * escala)

    return pygame.transform.scale(
        imagem,
        (nova_largura, nova_altura)
    )


sprites_inimigos_base = [
    carregar_inimigo("imagens/inimigos/torneirinha.png"),
    carregar_inimigo("imagens/inimigos/garrafinha.png"),
    carregar_inimigo("imagens/inimigos/cano_vivo.png"),
    carregar_inimigo("imagens/inimigos/poca_maldita.png")
]


# Configurações do chão
CHAO_Y = 450

ALTURA_CHAO_INIMIGO = CHAO_Y - 40
ALTURA_AR_INIMIGO = CHAO_Y - 150


# Jogador
agua = pygame.Rect(
    375,
    CHAO_Y - 50,
    50,
    50
)

agua_pos = pygame.Vector2(
    agua.x,
    agua.y
)

velocidade_base_agua = 300
velocidade_agua = velocidade_base_agua
direcao_agua = "direita"


# Pulo
velocidade_vertical = 0
forca_pulo = -650
gravidade = 1800
no_chao = True


# Animação
indice_animacao = 0
tempo_animacao = 0
intervalo_animacao = 0.15


# Ataque
atacando = False
duracao_ataque = 0.2
tempo_ataque = 0


# Pontuação
pontuacao = 0


# Melhorias do Água
inimigos_por_melhoria = 10
aumento_velocidade_agua = 0.05


# Ondas
onda = 1
QUANTIDADE_INIMIGOS = 5

velocidade_inimigos = 180
aumento_velocidade_inimigos = 10
velocidade_maxima_inimigos = 400

intervalo_ondas = 1
tempo_onda = 0

inimigos = []
posicoes_inimigos = []
alturas_inimigos = []
sprites_dos_inimigos = []


# Criar uma onda
def criar_onda():

    inimigos.clear()
    posicoes_inimigos.clear()
    alturas_inimigos.clear()
    sprites_dos_inimigos.clear()

    for i in range(QUANTIDADE_INIMIGOS):

        x = -(i * 130 + random.randint(50, 90))

        if random.choice([True, False]):
            y = ALTURA_CHAO_INIMIGO
        else:
            y = ALTURA_AR_INIMIGO

        inimigo = pygame.Rect(
            x,
            y,
            40,
            40
        )

        inimigos.append(inimigo)
        posicoes_inimigos.append(float(x))
        alturas_inimigos.append(y)

        sprites_dos_inimigos.append(
            random.choice(sprites_inimigos_base)
        )


# Criar primeira onda
criar_onda()


# Vida da sala
vida_maxima = 100
vida = 100


# Barra de vida
barra_x = 250
barra_y = 20
barra_largura = 300
barra_altura = 25


# Game Over
game_over = False


# Loop principal
rodando = True

while rodando:

    delta_time = relogio.tick(60) / 1000

    # Eventos
    for evento in pygame.event.get():

        if evento.type == pygame.QUIT:
            rodando = False

        if not game_over and evento.type == pygame.KEYDOWN:

            # Pular
            if evento.key == pygame.K_w and no_chao:

                velocidade_vertical = forca_pulo
                no_chao = False

            # Atacar
            if evento.key == pygame.K_s and not atacando:

                atacando = True
                tempo_ataque = duracao_ataque


    # Atualização do jogo
    if not game_over:

        # Calcular velocidade do Água
        melhorias = pontuacao // inimigos_por_melhoria

        velocidade_agua = velocidade_base_agua * (
            1 + melhorias * aumento_velocidade_agua
        )


        # Movimento horizontal
        teclas = pygame.key.get_pressed()

        movendo = False

        if teclas[pygame.K_a]:

            agua_pos.x -= velocidade_agua * delta_time
            direcao_agua = "esquerda"
            movendo = True

        if teclas[pygame.K_d]:

            agua_pos.x += velocidade_agua * delta_time
            direcao_agua = "direita"
            movendo = True


        # Limites horizontais
        agua_pos.x = max(
            0,
            min(agua_pos.x, LARGURA - agua.width)
        )

        agua.x = round(agua_pos.x)


        # Física do pulo
        agua_pos.y += velocidade_vertical * delta_time
        velocidade_vertical += gravidade * delta_time

        agua.y = round(agua_pos.y)

        # Limite superior
        if agua.top < 0:

            agua.top = 0
            agua_pos.y = agua.y
            velocidade_vertical = 0

        # Colisão com o chão
        if agua.bottom >= CHAO_Y:

            agua.bottom = CHAO_Y
            agua_pos.y = agua.y

            velocidade_vertical = 0
            no_chao = True


        # Temporizador do ataque
        if atacando:

            tempo_ataque -= delta_time

            if tempo_ataque <= 0:
                atacando = False


        # Animação de caminhada
        if movendo and not atacando:

            tempo_animacao += delta_time

            if tempo_animacao >= intervalo_animacao:

                tempo_animacao = 0
                indice_animacao = (indice_animacao + 1) % 2

        else:

            indice_animacao = 0
            tempo_animacao = 0


        # Escolher sprite do Água
        if atacando:

            if direcao_agua == "direita":
                sprite_atual = agua_atacando_direita
            else:
                sprite_atual = agua_atacando_esquerda

        elif movendo:

            if direcao_agua == "direita":
                sprite_atual = agua_andando_direita[indice_animacao]
            else:
                sprite_atual = agua_andando_esquerda[indice_animacao]

        else:

            if direcao_agua == "direita":
                sprite_atual = agua_parado_direita
            else:
                sprite_atual = agua_parado_esquerda


        # Área de ataque
        area_ataque = None

        if atacando:

            if direcao_agua == "direita":

                area_ataque = pygame.Rect(
                    agua.right,
                    agua.y - 50,
                    55,
                    150
                )

            else:

                area_ataque = pygame.Rect(
                    agua.left - 55,
                    agua.y - 50,
                    55,
                    150
                )


        # Atualização dos inimigos
        for i in range(len(inimigos) - 1, -1, -1):

            inimigo = inimigos[i]

            # Posição anterior
            x_anterior = inimigo.x

            # Movimento
            posicoes_inimigos[i] += velocidade_inimigos * delta_time
            inimigo.x = round(posicoes_inimigos[i])

            # Verificar se foi atingido
            if area_ataque:

                largura_percurso = max(
                    inimigo.width,
                    inimigo.right - x_anterior
                )

                percurso_inimigo = pygame.Rect(
                    x_anterior,
                    inimigo.y,
                    largura_percurso,
                    inimigo.height
                )

                if area_ataque.colliderect(percurso_inimigo):

                    inimigos.pop(i)
                    posicoes_inimigos.pop(i)
                    alturas_inimigos.pop(i)
                    sprites_dos_inimigos.pop(i)

                    pontuacao += 1

                    continue

            # Verificar se escapou
            if inimigo.left >= LARGURA:

                vida = max(0, vida - 10)

                inimigos.pop(i)
                posicoes_inimigos.pop(i)
                alturas_inimigos.pop(i)
                sprites_dos_inimigos.pop(i)


        # Verificar Game Over
        if vida <= 0:

            game_over = True


        # Verificar se todos foram eliminados
        if not game_over:

            if len(inimigos) == 0:

                tempo_onda += delta_time

                if tempo_onda >= intervalo_ondas:

                    onda += 1

                    # Aumentar velocidade dos inimigos
                    velocidade_inimigos = min(
                        velocidade_inimigos + aumento_velocidade_inimigos,
                        velocidade_maxima_inimigos
                    )

                    criar_onda()

                    tempo_onda = 0

            else:

                tempo_onda = 0


    # Desenho
    tela.blit(fundo, (0, 0))


    if not game_over:

        # Barra de vida
        pygame.draw.rect(
            tela,
            CINZA,
            (barra_x, barra_y, barra_largura, barra_altura)
        )

        largura_vida = int(
            barra_largura * (vida / vida_maxima)
        )

        pygame.draw.rect(
            tela,
            VERDE,
            (barra_x, barra_y, largura_vida, barra_altura)
        )

        pygame.draw.rect(
            tela,
            BRANCO,
            (barra_x, barra_y, barra_largura, barra_altura),
            2
        )


        # Onda
        texto_onda = fonte_onda.render(
            f"Onda: {onda}",
            True,
            BRANCO
        )

        tela.blit(
            texto_onda,
            (15, 20)
        )


        # Pontuação
        texto_pontuacao = fonte_pontuacao.render(
            str(pontuacao),
            True,
            BRANCO
        )

        tela.blit(
            texto_pontuacao,
            (
                LARGURA - texto_pontuacao.get_width() - 15,
                20
            )
        )


        # Água
        tela.blit(
            sprite_atual,
            (
                agua.centerx - LARGURA_AGUA // 2,
                agua.bottom - ALTURA_AGUA
            )
        )


        # Inimigos
        for i, inimigo in enumerate(inimigos):

            sprite_inimigo = sprites_dos_inimigos[i]

            tela.blit(
                sprite_inimigo,
                (
                    inimigo.centerx - sprite_inimigo.get_width() // 2,
                    inimigo.centery - sprite_inimigo.get_height() // 2
                )
            )


    else:

        # Tela de Game Over
        texto_game_over = fonte_game_over.render(
            "GAME OVER",
            True,
            VERMELHO
        )

        texto_game_over_rect = texto_game_over.get_rect(
            center=(LARGURA // 2, ALTURA // 2 - 40)
        )

        tela.blit(
            texto_game_over,
            texto_game_over_rect
        )

        texto_resultado = fonte_resultado.render(
            f"Inimigos derrotados: {pontuacao}",
            True,
            BRANCO
        )

        texto_resultado_rect = texto_resultado.get_rect(
            center=(LARGURA // 2, ALTURA // 2 + 35)
        )

        tela.blit(
            texto_resultado,
            texto_resultado_rect
        )


    pygame.display.flip()


pygame.quit()
