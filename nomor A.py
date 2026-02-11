import cv2
import mediapipe as mp

# Inisialisasi mediapipe
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(min_detection_confidence=0.7, min_tracking_confidence=0.5)

# Webcam
capture = cv2.VideoCapture(0)

while True:
    success, img = capture.read()
    if not success:
        print("Gagal menangkap kamera")
        break

    # Konversi ke RGB untuk mediapipe
    imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    result = hands.process(imgRGB)

    # Deteksi tangan
    if result.multi_hand_landmarks:
        print("tangan")
    else:
        print("tidak ada")

    # Tampilkan frame webcam (selalu)
    cv2.imshow("Webcam - Tekan Q untuk keluar", img)

    # Tekan 'q' untuk keluar
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Bersihkan
capture.release()
cv2.destroyAllWindows()
