import cv2
from datetime import datetime

# Abrir webcam
cap = cv2.VideoCapture(0)
cap.set(3, 640)  # largura
cap.set(4, 480)  # altura

# Posição e tamanho do retângulo (x, y, largura, altura)
rect = [160, 120, 200, 150]

print("WASD = mover | +/- = tamanho | S = salvar | Q = sair")

while True:
    ret, frame = cap.read()
    if not ret: break
    
    # Desenhar retângulo verde
    x, y, w, h = rect
    cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 3)
    
    # Mostrar vídeo
    cv2.imshow('Webcam', frame)
    
    key = cv2.waitKey(1) & 0xFF
    
    # Mover retângulo
    if key == ord('w'): rect[1] -= 5
    if key == ord('s'): rect[1] += 5
    if key == ord('a'): rect[0] -= 5
    if key == ord('d'): rect[0] += 5
    
    # Redimensionar
    if key in [ord('+'), ord('=')]: 
        rect[2] += 10; rect[3] += 10
    if key == ord('-'): 
        rect[2] -= 10; rect[3] -= 10
    
    # Salvar (z)
    if key == ord('z'):
        # Imagem completa
        nome = f"original_{datetime.now().strftime('%H%M%S')}.jpg"
        cv2.imwrite(nome, frame)
        
        # Recorte
        crop = frame[y:y+h, x:x+w]
        nome2 = f"recorte_{datetime.now().strftime('%H%M%S')}.jpg"
        cv2.imwrite(nome2, crop)
        
        print(f"Salvo: {nome} e {nome2}")
    
    # Sair (Q)
    if key == ord('q'): break

# Fechar tudo
cap.release()
cv2.destroyAllWindows()