#Teste para diminuir a poluição luminosa
#o veu sera definir aquela camada fina e forte de cor que não é pra aparecer na foto, 
#o objetivo desse teste é remover esse véu, que numa foto comum acaba sendo
#a luz de fundo deixada pela poluição luminosa

import cv2

arquivo = "noite.jpg"

imagem = cv2.imread(arquivo)

pequeno = cv2.resize(imagem, None, fx=0.1, fy=0.1) #diminui o veu temporariamente para aplicar o borro rapidamente

veu_pequeno = cv2.GaussianBlur(pequeno, (71, 71), 0) #aqui vai borrar a parte da imagem para pegar somente o seu reflexo

altura, largura = imagem.shape[:2] #define altura e largura na imagem

veu = cv2.resize(veu_pequeno, (largura, altura)) #aqui estica o veu para o seu tamanho original

forca = 0.75 #aqui define o quanto tirar do veu
base = 15 #brilho minimo que vai devolver pra foto depois de tirar o veu, pra n ficar muito escuro

limpa = cv2.addWeighted(imagem, 1.0, veu, -forca, base)

cv2.imshow("Antes", imagem)
cv2.imshow("Depois", limpa)
cv2.waitKey(0)

cv2.destroyAllWindows()

