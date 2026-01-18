from PIL import Image, ImageDraw, ImageFont

"""
PROJETO: Renderização de Casa com Pillow
AUTOR: Antigravity AI
DATA: 18 de Janeiro de 2026

JUSTIFICATIVAS:

1. Resolução (800x600):
   - A resolução de 800x600 pixels (proporção 4:3) foi escolhida por ser um padrão SVGA clássico, 
     proporcionando uma área de trabalho equilibrada para visualização em telas modernas sem 
     perder a nitidez dos detalhes geométricos. Ela permite que a casa seja grande o suficiente 
     para mostrar detalhes (como maçanetas e molduras) mantendo uma boa margem de respiro.

2. Sistema de Coordenadas:
   - No Pillow, a origem (0,0) está no canto superior esquerdo. 
   - O eixo X cresce para a direita e o eixo Y cresce para baixo.
   - Isso influencia o desenho, pois para "subir" o telhado, subtraímos valores de Y, 
     e para "alargar" a casa, somamos valores em X a partir do ponto inicial.

3. Proporções:
   - Centralização: A casa é baseada em um retângulo central. Para centralizar uma casa de 
     400px de largura em uma imagem de 800px, começamos em X = (800 - 400) / 2 = 200.
   - Parede (Corpo): 400x250 pixels.
   - Telhado: Altura de 150px (aproximadamente 60% da altura da parede), criando uma 
     estética clássica de casa colonial.
   - Porta: Largura de 80px (20% da largura da casa) e altura de 150px (60% da altura da parede).

4. Cores:
   - Foi utilizada uma paleta contrastante: Bege para as paredes (neutro/realista), 
     Escarlate para o telhado (tradicional), e Azul Marinho para as janelas para simular reflexo/vidro.
"""

# Configurações de Resolução
LARGURA = 800
ALTURA = 600

# Definição de Cores (RGB)
COR_FUNDO = (135, 206, 235)    # Sky Blue (Céu)
COR_GRAMA = (34, 139, 34)      # Forest Green (Chão/Grama)
COR_PAREDE = (245, 245, 220)   # Beige (Paredes)
COR_TELHADO = (178, 34, 34)    # Firebrick (Telhado)
COR_PORTA = (139, 69, 19)      # SaddleBrown (Porta de Madeira)
COR_JANELA = (100, 149, 237)   # CornflowerBlue (Vidro)
COR_MOLDURA = (255, 255, 255)  # Branco (Molduras e detalhes)
COR_MACANETA = (218, 165, 32)  # Goldenrod (Maçaneta)

# Cálculos de Posicionamento Centralizado
LARGURA_CASA = 400
ALTURA_CASA = 250
X_INICIAL = (LARGURA - LARGURA_CASA) // 2  # 200
Y_INICIAL = 300  # Base da casa em relação ao centro vertical

def desenhar_chao(draw):
    """Desenha a linha do horizonte e a grama."""
    # O chão começa onde a casa termina verticalmente
    draw.rectangle([0, Y_INICIAL + ALTURA_CASA, LARGURA, ALTURA], fill=COR_GRAMA)

def desenhar_parede(draw):
    """
    Desenha o retângulo principal da casa.
    X: De 200 a 600 (X_INICIAL + LARGURA_CASA)
    Y: De 300 a 550 (Y_INICIAL + ALTURA_CASA)
    """
    box = [X_INICIAL, Y_INICIAL, X_INICIAL + LARGURA_CASA, Y_INICIAL + ALTURA_CASA]
    draw.rectangle(box, fill=COR_PAREDE, outline="black", width=2)

def desenhar_telhado(draw):
    """
    Desenha o triângulo do telhado.
    O ponto superior (vértice) deve estar no centro horizontal da casa.
    Ponto esquerdo: (X_INICIAL, Y_INICIAL)
    Ponto direito: (X_INICIAL + LARGURA_CASA, Y_INICIAL)
    Ponto topo: (X_INICIAL + LARGURA_CASA/2, Y_INICIAL - 150)
    """
    topo_x = X_INICIAL + (LARGURA_CASA // 2)
    topo_y = Y_INICIAL - 150
    pontos = [
        (X_INICIAL - 20, Y_INICIAL),           # Canto esquerdo com um pouco de aba
        (X_INICIAL + LARGURA_CASA + 20, Y_INICIAL), # Canto direito com aba
        (topo_x, topo_y)                      # Vértice superior
    ]
    draw.polygon(pontos, fill=COR_TELHADO, outline="black")
    
    # Chaminé como extra
    draw.rectangle([X_INICIAL + 300, topo_y + 40, X_INICIAL + 340, Y_INICIAL - 50], fill=(70, 70, 70), outline="black")

def desenhar_porta(draw):
    """
    Desenha a porta centralizada horizontalmente na parede.
    Largura: 80px. Calculamos o centro da casa e subtraímos metade da largura da porta.
    """
    largura_p = 80
    altura_p = 140
    p_x1 = X_INICIAL + (LARGURA_CASA // 2) - (largura_p // 2)
    p_y1 = Y_INICIAL + ALTURA_CASA - altura_p
    p_x2 = p_x1 + largura_p
    p_y2 = Y_INICIAL + ALTURA_CASA
    
    # Porta principal
    draw.rectangle([p_x1, p_y1, p_x2, p_y2], fill=COR_PORTA, outline="black", width=2)
    
    # Maçaneta (demonstração de ponto/círculo)
    raio = 5
    m_x = p_x2 - 15
    m_y = p_y1 + (altura_p // 2)
    draw.ellipse([m_x - raio, m_y - raio, m_x + raio, m_y + raio], fill=COR_MACANETA, outline="black")

def desenhar_janelas(draw):
    """Desenha duas janelas simétricas."""
    tamanho = 70
    offset_x = 50
    offset_y = 40
    
    # Janela Esquerda
    j1_x1 = X_INICIAL + offset_x
    j1_y1 = Y_INICIAL + offset_y
    draw.rectangle([j1_x1, j1_y1, j1_x1 + tamanho, j1_y1 + tamanho], fill=COR_JANELA, outline=COR_MOLDURA, width=3)
    # Grades da janela (ImageDraw.line)
    draw.line([j1_x1 + tamanho/2, j1_y1, j1_x1 + tamanho/2, j1_y1 + tamanho], fill="black", width=1)
    draw.line([j1_x1, j1_y1 + tamanho/2, j1_x1 + tamanho, j1_y1 + tamanho/2], fill="black", width=1)

    # Janela Direita
    j2_x1 = X_INICIAL + LARGURA_CASA - offset_x - tamanho
    j2_y1 = Y_INICIAL + offset_y
    draw.rectangle([j2_x1, j2_y1, j2_x1 + tamanho, j2_y1 + tamanho], fill=COR_JANELA, outline=COR_MOLDURA, width=3)
    # Grades
    draw.line([j2_x1 + tamanho/2, j2_y1, j2_x1 + tamanho/2, j2_y1 + tamanho], fill="black", width=1)
    draw.line([j2_x1, j2_y1 + tamanho/2, j2_x1 + tamanho, j2_y1 + tamanho/2], fill="black", width=1)

def adicionar_assinatura(draw):
    """
    Adiciona o nome do autor no telhado.
    Calculamos uma posição centralizada dentro do triângulo do telhado.
    """
    texto = "META REI MAC"
    
    # Tenta carregar uma fonte padrão, senão usa a básica
    try:
        # Tenta carregar a fonte Arial ou similar do sistema Windows
        font = ImageFont.truetype("arial.ttf", 20)
    except:
        font = ImageFont.load_default()
    
    # Calcula posição (centro horizontal do telhado, um pouco abaixo do topo)
    topo_x = X_INICIAL + (LARGURA_CASA // 2)
    topo_y = Y_INICIAL - 80 # Posição estratégica no meio do telhado
    
    # No Pillow >= 8.0.0 usamos textanchor='mm' para centralizar no ponto
    draw.text((topo_x, topo_y), texto, fill="white", font=font, anchor="mm")

# --- EXECUÇÃO PRINCIPAL ---

# 1. Criar a tela (Imagem)
img = Image.new('RGB', (LARGURA, ALTURA), COR_FUNDO)
draw = ImageDraw.Draw(img)

# 2. Chamar funções de desenho (ordem importa para sobreposição/layers)
desenhar_chao(draw)
desenhar_parede(draw)
desenhar_telhado(draw)
desenhar_porta(draw)
desenhar_janelas(draw)
adicionar_assinatura(draw)

# 3. Salvar e Mostrar
nome_arquivo = 'casa.png'
img.save(nome_arquivo)
print(f"Sucesso! A imagem '{nome_arquivo}' foi gerada com base nos cálculos de coordenadas.")
img.show()
