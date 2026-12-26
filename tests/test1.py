#Teste de criação da mascara que amplifica as estrelas

import cv2

caminho = "noite.jpg"

imagem = cv2.imread(caminho)


cinza = cv2.cvtColor(imagem, cv2.COLOR_BGR2GRAY)

_, mascara = cv2.threshold(cinza, 185, 255, cv2.THRESH_BINARY)

limpa = cv2.fastNlMeansDenoisingColored(
    imagem, 
    None,
    6,
    8,
    7,
    21
)

resultado = limpa.copy()

resultado[mascara == 255] = imagem[mascara == 255]

mascarabgr = cv2.cvtColor(mascara, cv2.COLOR_GRAY2BGR)
comparacao = cv2.hconcat([mascarabgr, resultado])

cv2.imshow("Mascara ", mascara)
cv2.imshow("Resultado ", resultado)
cv2.waitKey(0)
cv2.destroyAllWindows()