import cv2

caminho1 = cv2.imread("resultado_final3.jpg")
caminho2 = cv2.imread("resultado_final4.jpg")

imagem = caminho1
imagem2 = caminho2

comparacao = cv2.hconcat([imagem, imagem2])
cv2.imshow("Metodo 1 | Metodo 2", comparacao)

cv2.waitKey(0)
cv2.destroyAllWindows()

