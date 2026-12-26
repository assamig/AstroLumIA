#Teste para suavizar a foto e diferenciar ruido de estrela

import cv2

arquivo = "noite.jpg"

imagem = cv2.imread(arquivo) #le o arquivo

cinza = cv2.cvtColor(imagem, cv2.COLOR_BGR2GRAY)

suave = cv2.GaussianBlur(cinza, (3, 3), 0) #suaviza a foto em cinza com gaussianblur pq oq for ruido de 1 pixel, tira, e oq for estrela mantem ja que tem mais de 1 pixel ao redor de estrela

molde = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)) #um molde que faz um recorte de elementos que vao ficar, maior que a dimensao em numero é tirada da foto

so_estrela = cv2.morphologyEx(suave, cv2.MORPH_TOPHAT, molde) #aqui aplica o molde na foto, considerando que  o top heat vai pegar oq for mais brilhante se baseando no molde pra tbm reduzir o ruido

_, mascara = cv2.threshold(so_estrela, 50, 255, cv2.THRESH_BINARY) #aplica uma mascara, o brilho que tiver acima de 50 transforma em branco e o resto joga fora

altura = mascara.shape[0] #pega o tamanho da foto

horizonte = int(altura * 0.65) #define a linha do horizonte

kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3)) #aqui pega elementos dnv que for acima da marcação pra justamente, é esse kernel que vai ser aplicado pra dilatar o brilho ao redor do ponto, por isso a marcação é baixa

mascara = cv2.dilate(mascara, kernel, iterations=1) # atualiza a mascara e aplica a dilatacao

mascara[horizonte:, :] = 0 #atualiza a mascara pra aplicar o recorte do horizonte

limpa = cv2.fastNlMeansDenoisingColored(imagem, None, 5, 5, 7, 21) #limpa o ruido da foto

resultado = limpa.copy() #o resultado final vai a limpeza

resultado[mascara == 255] = imagem[mascara == 255] #aplica a msascara tanto no resultado final tanto na foto inicial

def redimensionar(img): #funcao pra caber na tela
    return cv2.resize(img, None, fx=0.5, fy=0.5) #resize é refazer o tamanho, passando esses parametros aqui, tanto de tamanho de x e y


comparacao = cv2.hconcat([redimensionar(imagem), redimensionar(resultado)])
cv2.imshow("Original", imagem)
cv2.imshow("Resultado final", resultado)

cv2.waitKey(0)
cv2.destroyAllWindows()

