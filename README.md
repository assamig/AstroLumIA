# AstroLumIA

AstroLumIA é uma aplicação de inteligência artificial aplicada ao processamento de fotos do céu noturno em ambientes com poluição luminosa, como cidades.

A ideia do projeto não é criar estrelas que não existiam na imagem. O objetivo é revelar pontos de luz que já estavam na foto, mas ficaram difíceis de enxergar porque o brilho da cidade, o véu luminoso e o ruído visual ofuscavam os detalhes.

O projeto combina processamento de imagem com OpenCV e uma interface simples feita com Gradio. A aplicação permite comparar a imagem original com o resultado e ajustar a intensidade da remoção da poluição luminosa.

## O que a aplicação faz

O processamento acontece em etapas:

1. **Identifica possíveis estrelas**

   A imagem é convertida para escala de cinza, suavizada com `GaussianBlur` e analisada com uma operação morfológica `TOPHAT`. Esse processo ajuda a separar pontos pequenos e brilhantes do restante da imagem.

2. **Cria uma máscara de estrelas**

   Os pontos encontrados são transformados em uma máscara binária. A máscara é dilatada para preservar um pouco da região ao redor das estrelas e o horizonte é excluído, evitando que elementos da cidade sejam tratados como estrelas.

3. **Reduz ruído sem apagar os pontos de luz**

   A imagem passa por uma redução de ruído com `fastNlMeansDenoisingColored`. Os pixels selecionados pela máscara são restaurados a partir da imagem original, ajudando a preservar as estrelas já presentes.

4. **Aumenta o contraste**

   O contraste é ajustado no canal de luminosidade com CLAHE, em espaço de cor LAB. Esse ajuste melhora a separação entre estrelas, céu e ruído.

5. **Remove o véu da poluição luminosa**

   A imagem é reduzida temporariamente e recebe um desfoque forte com `GaussianBlur`. Esse véu borrado é ampliado de volta ao tamanho original e removido da imagem por `addWeighted`.

6. **Devolve brilho às estrelas selecionadas**

   Depois dos filtros, uma nova máscara identifica as estrelas que permaneceram visíveis. A região dessa máscara recebe ganho de brilho e um halo suave, garantindo que o filtro não apague ou enfraqueça demais os pontos de luz.

## Os dois métodos testados

Durante o desenvolvimento, eu testei dois caminhos diferentes para trabalhar com contraste e desfoque.

### Método 1: desfoque primeiro, contraste depois

No primeiro método, a imagem recebia o `GaussianBlur` antes do aumento de contraste.

O problema apareceu depois: ao aumentar o contraste, a aplicação também intensificava o próprio desfoque. Em cenas com poluição luminosa, isso podia formar uma área de luz branca forte, que acabava ofuscando as estrelas e diminuindo a nitidez delas.

### Método 2: contraste primeiro, desfoque depois

No segundo método, o contraste da imagem era aumentado antes de aplicar o `GaussianBlur`.

Esse caminho mostrou um resultado melhor. O desfoque passou a trabalhar sobre uma imagem com mais separação entre os pontos claros e o fundo, removendo o véu luminoso sem intensificar tanto a luz branca que poderia esconder as estrelas.

Por isso, o segundo método foi escolhido para o projeto: **primeiro aumentar o contraste e depois aplicar o desfoque para remover a poluição visual**.

## O ajuste de brilho das estrelas

Depois de escolher o segundo método, foi acrescentada uma nova etapa de brilho.

Essa função cria um novo recorte de máscara isolando apenas as estrelas que continuam visíveis depois dos filtros anteriores. Em seguida, ela aplica ganho de brilho e um halo suave somente nessa região.

Essa etapa foi incluída depois de um feedback de um amigo que testou a aplicação. O retorno mostrou que os filtros poderiam deixar as estrelas mais difíceis de perceber, mesmo quando o véu da poluição luminosa tinha sido removido. O novo corte de máscara foi criado para preservar o brilho dessas estrelas e devolver a intensidade necessária sem criar novos pontos de luz.

## Tecnologias utilizadas

- Python
- OpenCV
- Gradio

## Como executar

### 1. Crie um ambiente virtual

```bash
python -m venv .venv
```

Ative o ambiente:

Windows:

```bash
.venv\Scripts\activate
```

Linux ou macOS:

```bash
source .venv/bin/activate
```

### 2. Instale as dependências

Na pasta do projeto, instale todas as dependências listadas no `requirements.txt`:

```bash
pip install -r requirements.txt
```

O arquivo contém os pacotes necessários para executar o projeto: `opencv-python` e `gradio`.

### 3. Execute a aplicação

Na pasta do projeto:

```bash
python app.py
```

Ao executar localmente, o Gradio abrirá a interface no endereço configurado pelo servidor.

## Hospedagem no Render

O projeto está hospedado no Render. Para funcionar nesse ambiente, o `app.py` configura o Gradio para ouvir em `0.0.0.0`, permitindo que o serviço receba conexões externas.

A porta é obtida da variável de ambiente `PORT` que por padrão vale 10000.

```python
porta = int(os.environ.get("PORT", 7860))
app.launch(server_name="0.0.0.0", server_port=porta)
```

No Render, a plataforma fornece o valor de `PORT` automaticamente. Em uma execução local, o aplicativo usa a porta `7860` caso nenhuma variável tenha sido definida.

## Como usar

1. Envie uma foto do céu noturno.
2. Ajuste o controle **Quanto de poluição luminosa remover**.
3. Compare a imagem antes e depois usando o controle de comparação.

Valores menores ou maiores no controle alteram a intensidade aplicada antes do processamento principal. Para obter o melhor resultado, experimente valores diferentes conforme a quantidade de poluição presente na foto.

## Estrutura do projeto

```text
AstroLumIA/
├── app.py                  # Interface Gradio e pipeline principal
├── requirements.txt        # Dependências declaradas
└── tests/                  # Testes e experimentos de processamento
```

Os arquivos dentro de `tests/` registram experimentos separados para máscara, contraste, remoção do véu, comparação dos métodos e testes da interface.

## Observações

- O projeto foi feito para ampliar e revelar estrelas que já existem na imagem.
- O processamento atual usa OpenCV, não uma rede neural treinada, mas a proposta do projeto é aplicar inteligência artificial ao tratamento de imagens do céu noturno.
- Não usa um modelo treinado para inventar estrelas.
- Resultados podem variar conforme a resolução, o ruído e a intensidade da poluição luminosa da foto.
- Imagens com céu muito escuro, estrelas muito fracas ou forte presença de luz artificial podem exigir ajustes no controle da interface.
- A hospedagem da aplicação no Render fica inativa depois de 15 minutos sem acesso, e caso tenha novo acesso após esse período de inatividade, ela leva cerca de 1 minuto para ligar.
