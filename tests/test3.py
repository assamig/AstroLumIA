#Teste para criar o CLAHE, que vai melhorar o constrate da foto das estrelas
import cv2

arquivo = "noite.jpg"

imagem = cv2.imread(arquivo)

#converte de BGR para LAB (L é o brilho e A e B são o restante das cores)

lab = cv2.cvtColor(imagem, cv2.COLOR_BGR2LAB)

L, A, B = cv2.split(lab) #aqui separa um por um, assim L fica como o brilho

#cria o clahe para melhorar o contraste da foto, pegando quadro por quadro da foto e realçando

clahe = cv2.createCLAHE(clipLimit=1.5, tileGridSize=(5, 5))

#aplica o clahe no L

L_constrastado = clahe.apply(L)

montagem = cv2.merge([L_constrastado, A, B]) #junta o L ja melhorado com A e B de volta
resultado = cv2.cvtColor(montagem, cv2.COLOR_LAB2BGR) #transforma de volta pra BGR

cv2.imshow("Antes", imagem)

cv2.imshow("Depois", resultado)

cv2.waitKey(0)
cv2.destroyAllWindows()