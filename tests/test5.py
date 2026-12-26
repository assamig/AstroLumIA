#Teste com a biblioteca de interface visual Gradio
from test_astrolumiav1 import entrada
import gradio as gr
import cv2

def remover_veu(img, qtd):
    bgr = cv2.cvtColor(img, cv2.COLOR_RGB2BGR)
    resultado = cv2.convertScaleAbs(bgr, alpha=qtd, beta=1)
    resultado = cv2.cvtColor(resultado, cv2.COLOR_BGR2RGB)

    return (img, entrada(resultado))


app = gr.Interface(
    fn=remover_veu,
    inputs=[gr.Image(label="Envie sua foto"),
            gr.Slider(0.1, 1, value=0.6, label="Quanto remover")],
            outputs=gr.ImageSlider("Antes | Depois"),
            title="AstroLumIA 1.0"
)

app.launch()