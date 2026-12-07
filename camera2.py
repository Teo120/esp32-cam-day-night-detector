import cv2
import numpy as np
import time

# URL-ul stream-ului ESP32-CAM (de obicei MJPEG)
#STREAM_URL = "http://192.168.2.42:81/stream"
#STREAM_URL = "http://zmtl.zapto.org:10081/stream"
#STREAM_URL="http://zmtl.zapto.org:10081/stream"
STREAM_URL="http://10.84.109.203:81/stream"

ZI = 90
NOAPTE = 60

def get_brightness(frame):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    return np.mean(gray)

def calculeaza_iluminare(cadru):
    # Convertim imaginea color în tonuri de gri 
    gri = cv2.cvtColor(cadru, cv2.COLOR_BGR2GRAY)
    #media pixelilor
    iluminare_relativa = np.mean(gri) / 255.0
    return iluminare_relativa

def iluminare_in_lux(iluminare_relativa):
    # valoare estimativa pt iluminare maxima(complet alb)
    lux_la_maxim = 10000.0
    iluminare_lux = iluminare_relativa * lux_la_maxim
    return iluminare_lux

def main():
    cap = cv2.VideoCapture(STREAM_URL)
    if not cap.isOpened():
        print("Nu m-am putut conecta la stream.")
        return

    state = "necunoscut"

    while True:
        ret, frame = cap.read()
        if not ret:
            print("Frame pierdut, reîncerc...")
            time.sleep(1)
            continue

        brightness = get_brightness(frame)
        # Iluminarea relativă (0-1) a imaginii, apoi transformarea ei în lux
        iluminare = calculeaza_iluminare(frame)
        iluminare_lux = iluminare_in_lux(iluminare)

        if brightness > ZI:
            state = "ZI"
            cv2.imwrite("zi.jpg", frame)
        elif brightness < NOAPTE:
            state = "NOAPTE"
            cv2.imwrite("noapte.jpg", frame)

        print(f"Afara este: {state} | luminozitate: {brightness:.1f} | ~{iluminare_lux:.0f} lux")

        cv2.putText(frame, state, (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
        cv2.imshow("ESP32-CAM", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()