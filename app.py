#Programa principal
import cv2
import gradio as gr
import os

def submeter_mascara(img):
    cinza = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    suavizar = cv2.GaussianBlur(cinza, (3, 3), 0)

    molde = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9))

    somente_estrela = cv2.morphologyEx(suavizar, cv2.MORPH_TOPHAT, molde)

    _, mascara = cv2.threshold(somente_estrela, 50, 255, cv2.THRESH_BINARY)

    altura = img.shape[0]

    horizonte = int(altura * 0.65)

    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))
    mascara = cv2.dilate(mascara, kernel, iterations=1)
    mascara[horizonte: , :] = 0

    limpa = cv2.fastNlMeansDenoisingColored(img, None, 5, 5, 7, 21)

    resultado = limpa.copy()

    resultado[mascara == 255] = img[mascara == 255]
    return resultado


def diminuir_poluicao_luminosa(img):
    foto_pequena = cv2.resize(img, None, fx=0.1, fy=0.1)
    veu_pequeno = cv2.GaussianBlur(foto_pequena, (71, 71), 0)

    altura, largura = img.shape[:2]

    veu = cv2.resize(veu_pequeno, (largura, altura))

    forca = 0.75
    base = 15
    limpa = cv2.addWeighted(img, 1, veu, -forca, base)

    return limpa



def clahe_melhorar_contraste(img):
    lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB)

    L, A, B = cv2.split(lab)

    clahe = cv2.createCLAHE(clipLimit=1.5, tileGridSize=(5,5))

    L_contrastado = clahe.apply(L)
    montar = cv2.merge([L_contrastado, A, B])
    resultado = cv2.cvtColor(montar, cv2.COLOR_LAB2BGR)

    return resultado

def aumentar_luzes(img):
    cinza = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    suavizar = cv2.GaussianBlur(cinza, (3, 3), 0)
    
    molde = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9))
    
    somente_estrela = cv2.morphologyEx(suavizar, cv2.MORPH_TOPHAT, molde)
    
    _, mascara = cv2.threshold(somente_estrela, 50, 255, cv2.THRESH_BINARY)


    foco = cv2.bitwise_and(img, img, mask=mascara)
    ganho = 1.5
    brilho = cv2.convertScaleAbs(foco, alpha=ganho, beta=0)
    halo = cv2.GaussianBlur(brilho, (0, 0), 3)
    resultado = cv2.add(img, halo)
    resultado = cv2.addWeighted(resultado, 1.0, halo, 0.5, 0) 
    return resultado

def entrada(img):
    saida_submeter_mascara = submeter_mascara(img)
    saida_melhorar_contraste = clahe_melhorar_contraste(saida_submeter_mascara)
    saida_diminuir_poluicao = diminuir_poluicao_luminosa(saida_melhorar_contraste)
    saida_aumentar_luz = aumentar_luzes(saida_diminuir_poluicao)

    return saida_aumentar_luz



def receber_entrada(img, qtd):
    if img is None or getattr(img, "size", 0) == 0:
        raise gr.Error("Envie uma imagem antes de aplicar o filtro.")

    bgr = cv2.cvtColor(img, cv2.COLOR_RGB2BGR) #Converte de rgb para bgr, opencv trabalha com bgr e gradio com rgb, so no final converte pra rgb de volta
    resultado = cv2.convertScaleAbs(bgr, alpha=qtd, beta=1)
    resultado = cv2.cvtColor(resultado, cv2.COLOR_BGR2RGB)

    return (img, entrada(resultado))

app = gr.Interface(
    fn=receber_entrada,
    inputs=[gr.Image(label="Envie sua foto"),
           gr.Slider(0.4, 1.5, value=0.6, label="Quanto de poluição luminosa remover:")],
    outputs=gr.ImageSlider("Antes do filtro | Depois do filtro"),
    title="AstroLumIA",
    description="Transforme o seu celular em um telescópio usando IA. " \
    "Capture estrelas e planetas do céu noturno de forma nítida, sem os gargalos da poluição luminosa e limites do seu celular."
)


if __name__ == "__main__":
    porta = int(os.environ.get("PORT", 7860))
    app.launch(server_name="0.0.0.0", server_port=porta)
