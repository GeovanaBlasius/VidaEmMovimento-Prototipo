import mediapipe as mp
import numpy as np

class AnalisadorFisio:
    def __init__(self, model_path):
        self.options = mp.tasks.vision.PoseLandmarkerOptions(
            base_options=mp.tasks.BaseOptions(model_asset_path=model_path),
            running_mode=mp.tasks.vision.RunningMode.VIDEO
        )
        self.detector = mp.tasks.vision.PoseLandmarker.create_from_options(self.options)

    def calcular_inclinacao(self, pescoco, cintura):
        dx = cintura[0] - pescoco[0]
        dy = cintura[1] - pescoco[1]
        radianos = np.arctan2(dy, dx)
        return np.abs(radianos * 180.0 / np.pi)

    def extrair_dados_pose(self, landmarks, lado):
        nariz = [landmarks[0].x, landmarks[0].y]
        pescoco = [(landmarks[11].x + landmarks[12].x)/2,
                   (landmarks[11].y + landmarks[12].y)/2]
        cintura = [(landmarks[23].x + landmarks[24].x)/2,
                   (landmarks[23].y + landmarks[24].y)/2]

        if lado == "ESQUERDO":
            pulso = [landmarks[16].x, landmarks[16].y]
            pontos = [12, 14, 16]
        else:
            pulso = [landmarks[15].x, landmarks[15].y]
            pontos = [11, 13, 15]

        return nariz, pescoco, cintura, pulso, pontos

    def fechar(self):
        self.detector.close()