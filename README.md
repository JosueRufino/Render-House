# RenderHouse: Renderização Geométrica com Pillow (PIL)

Este projeto foi desenvolvido como um exercício acadêmico para demonstrar a aplicação prática de conceitos de geometria computacional, sistemas de coordenadas e manipulação de imagens utilizando a biblioteca **Pillow (PIL)** em Python.

## 📋 Sobre o Projeto

O programa renderiza uma imagem de uma casa simples, calculando dinamicamente o posicionamento de cada elemento para garantir centralização e proporções realistas em uma tela de 800x600 pixels.

### Requisitos Atendidos:
- **Resolução**: 800x600 pixels.
- **Geometria**: Uso de retângulos, polígonos, linhas e elipses.
- **Elementos**: Parede principal, telhado, porta, janelas, maçaneta, chaminé e ambiente (céu/grama).
- **Cores**: Definição em RGB para cada componente.

## 📐 Especificações Técnicas

### Sistema de Coordenadas
O Pillow utiliza um sistema onde a origem `(0,0)` localiza-se no **canto superior esquerdo**. 
- O eixo **X** aumenta para a direita.
- O eixo **Y** aumenta para baixo.

### Justificativas de Design
1. **Resolução (800x600)**: Escolhida para fornecer clareza visual e espaço suficiente para detalhamento sem exigir processamento excessivo.
2. **Centralização**: A casa possui uma largura fixa de 400px. O cálculo `(Largura_Total - Largura_Casa) / 2` garante que ela esteja perfeitamente alinhada ao centro horizontal.
3. **Proporções**: 
   - A altura da parede é 250px.
   - O telhado possui uma altura de 150px (aprox. 60% da parede).
   - A porta é dimensionada em relação à altura total da parede para manter a verossimilhança.

## 🚀 Como Executar

1. **Pré-requisitos**:
   Certifique-se de ter o Python instalado. Se necessário, instale a biblioteca Pillow:
   ```bash
   pip install Pillow
   ```

2. **Rodar o Script**:
   ```bash
   python render_house.py
   ```

3. **Resultado**:
   O script gerará um arquivo `casa.png` no diretório atual e abrirá a imagem automaticamente.

## 🎨 Paleta de Cores (RGB)
- **Céu**: (135, 206, 235)
- **Grama**: (34, 139, 34)
- **Parede**: (245, 245, 220)
- **Telhado**: (178, 34, 34)
- **Porta**: (139, 69, 19)

---
*Desenvolvido como projeto acadêmico de demonstração de primitivas gráficas.*
