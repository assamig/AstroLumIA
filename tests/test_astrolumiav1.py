#montagem final do programa
import cv2


#Primeira etapa, criar a mascara de estrelas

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

#Segunda etapa, criar função que vai diminuir o veu da poluição luminosa
def diminuir_poluicao_luminosa(img):
    foto_pequena = cv2.resize(img, None, fx=0.1, fy=0.1)
    veu_pequeno = cv2.GaussianBlur(foto_pequena, (71, 71), 0)

    altura, largura = img.shape[:2]

    veu = cv2.resize(veu_pequeno, (largura, altura))

    forca = 0.75
    base = 15
    limpa = cv2.addWeighted(img, 1, veu, -forca, base)

    return limpa


#Terceira etapa, criar clahe para melhorar contraste
def clahe_melhorar_contraste(img):
    lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB)

    L, A, B = cv2.split(lab)

    clahe = cv2.createCLAHE(clipLimit=1.5, tileGridSize=(5,5))

    L_contrastado = clahe.apply(L)
    montar = cv2.merge([L_contrastado, A, B])
    resultado = cv2.cvtColor(montar, cv2.COLOR_LAB2BGR)

    return resultado


#Quarta etapa, criar função que isola somente o que é estrela atraves de uma mascara passada internamente, 
# para recortar so o que é luz de acordo com a mascara passada e destacar com um brilho pós recorte de mascara
def aumentar_luzes(img):
    cinza = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    suavizar = cv2.GaussianBlur(cinza, (3, 3), 0)
    
    molde = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9))
    
    somente_estrela = cv2.morphologyEx(suavizar, cv2.MORPH_TOPHAT, molde)
    
    _, mascara = cv2.threshold(somente_estrela, 50, 255, cv2.THRESH_BINARY)


    foco = cv2.bitwise_and(img, img, mask=mascara) #passa a mascara como o recorte para pegar somente o que é luz
    ganho = 1.5 #parametro do quanto de luz vai ganhar
    brilho = cv2.convertScaleAbs(foco, alpha=ganho, beta=0) #implementa o foco e o ganho e brilho
    halo = cv2.GaussianBlur(brilho, (0, 0), 3) #usa gaussianblur para borrar o recorte e deixar o brilho vazar 
    resultado = cv2.add(img, halo)
    resultado = cv2.addWeighted(resultado, 1.0, halo, 0.5, 0) #incrementa o resultado na foto, não estoura, fica cravado em 255

    return resultado


#Quarta etapa, função que recebe imagem de entrada
def entrada(img):
    saida_submeter_mascara = submeter_mascara(img)
    saida_melhorar_contraste = clahe_melhorar_contraste(saida_submeter_mascara)
    saida_diminuir_poluicao = diminuir_poluicao_luminosa(saida_melhorar_contraste)
    saida_aumentar_luzes = aumentar_luzes(saida_diminuir_poluicao)


    return saida_aumentar_luzes




#Aqui coloquei para executar somente se colocar para rodar aqui, pois 
#no teste 5, foi necessário importar a entrada sem chamar sua execução
if __name__ == "__main__":
    arquivo = "ceu_noturno1.jpeg"
    imagem = cv2.imread(arquivo)

    comparacao = cv2.hconcat([imagem, entrada(imagem)])
    cv2.imshow("Antes | Depois", comparacao)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    cv2.imwrite("resultado_final9.jpg", entrada(imagem)) #salva o arquivo do resultado final
#mude o nome do arquivo para não sobrescrever o que ja tem

    
