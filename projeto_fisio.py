import cv2
import os
import numpy as np
import mediapipe as mp
from motor_fisio import AnalisadorFisio

# --- CONFIGURAÇÕES ---
MODEL_PATH = 'pose_landmarker_full.task'
PASTA_EXERCICIOS = 'exercicios'
VIDEO_EXERCICIO = os.path.join(PASTA_EXERCICIOS, 'exercicio01.mp4')
IMG_AVISO = os.path.join("Aviso", "Aviso.png")

mostrar_aviso = True
clique = {"x": 0, "y": 0, "clicou": False}

def detectar_clique(event, x, y, flags, param):
    global clique
    if event == cv2.EVENT_LBUTTONDOWN:
        clique["x"] = x
        clique["y"] = y
        clique["clicou"] = True

def executar():
    global mostrar_aviso

    motor = AnalisadorFisio(MODEL_PATH)
    cap = cv2.VideoCapture(0)

    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

    video = cv2.VideoCapture(VIDEO_EXERCICIO)
    img_aviso = cv2.imread(IMG_AVISO)

    etapas = ["DIREITO", "ESQUERDO"]
    indice_etapa = 0
    contagem_pose = 0
    meta_frames = 120

    # Posicionamento
    pronto = False
    frames_visivel = 0

    print("Iniciando Sequência de Alongamento...")

    cv2.namedWindow('Vida em Movimento', cv2.WND_PROP_FULLSCREEN)
    cv2.setWindowProperty('Vida em Movimento', cv2.WND_PROP_FULLSCREEN, cv2.WINDOW_FULLSCREEN)
    cv2.setMouseCallback('Vida em Movimento', detectar_clique)

    tempo = 0

    while cap.isOpened() and indice_etapa < len(etapas):
        ret, frame = cap.read()
        if not ret:
            break

        frame = cv2.flip(frame, 1)
        h, w, _ = frame.shape

        # ================= AVISO =================
        if mostrar_aviso and img_aviso is not None:
            h_img, w_img = img_aviso.shape[:2]

            escala = 0.6
            fator = min((w * escala) / w_img, (h * escala) / h_img)

            novo_w = int(w_img * fator)
            novo_h = int(h_img * fator)

            aviso = cv2.resize(img_aviso, (novo_w, novo_h))

            x_offset = (w - novo_w) // 2
            y_offset = (h - novo_h) // 2

            frame[y_offset:y_offset+novo_h, x_offset:x_offset+novo_w] = aviso

            btn = (
                x_offset + int(novo_w * 0.3),
                y_offset + int(novo_h * 0.75),
                x_offset + int(novo_w * 0.7),
                y_offset + int(novo_h * 0.9)
            )

            if clique["clicou"]:
                if btn[0] <= clique["x"] <= btn[2] and btn[1] <= clique["y"] <= btn[3]:
                    mostrar_aviso = False
                clique["clicou"] = False

            cv2.imshow('Vida em Movimento', frame)
            cv2.waitKey(1)
            continue

        # ================= IA =================
        tempo += 1

        mp_img = mp.Image(
            image_format=mp.ImageFormat.SRGB,
            data=cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        )

        res = motor.detector.detect_for_video(mp_img, tempo)

        # Detectar visibilidade
        if res.pose_landmarks:
            frames_visivel += 1
        else:
            frames_visivel = 0

        # ================= POSICIONAMENTO =================
        if not pronto:
            if frames_visivel < 30:
                cv2.putText(frame, "Fique visivel na camera", (50, 200),
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)

                cv2.putText(frame, "Posicione seu corpo inteiro", (50, 250),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.8, (200, 200, 200), 2)
            else:
                cv2.putText(frame, "Posicao detectada!", (50, 200),
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

                pronto = True

            cv2.imshow('Vida em Movimento', frame)
            cv2.waitKey(1)
            continue

        # ================= EXERCÍCIO =================
        lado_atual = etapas[indice_etapa]

        inclinacao = 0
        mao_ok = False
        cor_status = (0, 0, 255)
        mensagem = "Fique visivel na camera"

        if res.pose_landmarks:
            landmarks = res.pose_landmarks[0]
            nariz, pescoco, cintura, pulso, pts_braco = motor.extrair_dados_pose(landmarks, lado_atual)

            inclinacao = motor.calcular_inclinacao(pescoco, cintura)
            mao_ok = pulso[1] < nariz[1]

            meta_angular = 110 if lado_atual == "ESQUERDO" else 70
            erro = abs(inclinacao - meta_angular)

            if not mao_ok:
                mensagem = "Levante mais o braco acima da cabeca"
            elif erro > 40:
                mensagem = "Incline bem mais o corpo"
            elif erro > 20:
                mensagem = "Incline um pouco mais"
            elif erro > 10:
                mensagem = "Quase la, ajuste um pouco"
            else:
                mensagem = "Perfeito, continue assim"

            if not mao_ok or erro > 40:
                cor_status = (255, 0, 0)
            elif erro > 20:
                cor_status = (0, 0, 255)
            else:
                cor_status = (0, 255, 0)

            if erro <= 20 and mao_ok:
                contagem_pose += 1
            else:
                contagem_pose = max(0, contagem_pose - 1)

            cv2.line(frame,
                     (int(pescoco[0]*w), int(pescoco[1]*h)),
                     (int(cintura[0]*w), int(cintura[1]*h)),
                     cor_status, 2)

            for i in range(len(pts_braco)-1):
                s, e = landmarks[pts_braco[i]], landmarks[pts_braco[i+1]]
                cv2.line(frame,
                         (int(s.x*w), int(s.y*h)),
                         (int(e.x*w), int(e.y*h)),
                         cor_status, 3)

        # ================= VÍDEO DO EXERCÍCIO =================
        ret_video, frame_video = video.read()

        if not ret_video:
            video.set(cv2.CAP_PROP_POS_FRAMES, 0)
            ret_video, frame_video = video.read()

        frame_video = cv2.resize(frame_video, (200, 300))
        frame[20:320, w-220:w-20] = frame_video

        cv2.rectangle(frame, (w-220, 20), (w-20, 320), (255, 255, 255), 2)

        # ================= INTERFACE =================
        braco = lado_atual

        cv2.putText(frame, f"Levante o braco acima da cabeca: {braco}", (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)

        cv2.putText(frame, f"Incline o corpo para o lado: {lado_atual}", (20, 70),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)

        barra_altura = 200
        barra_largura = 30
        x_barra = 20
        y_barra = 100

        progresso = int((contagem_pose / meta_frames) * barra_altura)

        cv2.rectangle(frame, (x_barra, y_barra),
                      (x_barra + barra_largura, y_barra + barra_altura),
                      (40, 40, 40), -1)

        cv2.rectangle(frame,
                      (x_barra, y_barra + barra_altura - progresso),
                      (x_barra + barra_largura, y_barra + barra_altura),
                      (0, 255, 0), -1)

        cv2.putText(frame, mensagem,
                    (20, h - 20),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8,
                    cor_status,
                    2)

        if contagem_pose >= meta_frames:
            indice_etapa += 1
            contagem_pose = 0

        cv2.imshow('Vida em Movimento', frame)

        if cv2.waitKey(1) & 0xFF == 27:
            break

    print("Exercício Finalizado!")
    motor.fechar()
    cap.release()
    cv2.destroyAllWindows()
    video.release()

if __name__ == "__main__":
    executar()