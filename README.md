# Vida em Movimento · Protótipo

Primeira versão do Vida em Movimento: um exercício de inclinação lateral guiado, em que a webcam acompanha a postura da pessoa em tempo real. A versão completa (com interface PySide6, três exercícios e instalador) está em [VidaEmMovimento-IHC](https://github.com/GeovanaBlasius/VidaEmMovimento-IHC).

![Python](https://img.shields.io/badge/Python-3.11%20%7C%203.12-blue?logo=python) ![OpenCV](https://img.shields.io/badge/OpenCV-janela-red) ![MediaPipe](https://img.shields.io/badge/MediaPipe-Pose-orange) ![Status](https://img.shields.io/badge/status-prot%C3%B3tipo-lightgrey)

## Contexto

Protótipo da disciplina de **Interação Humano-Computador (IHC)** do curso de Ciência da Computação do IFC Campus Rio do Sul, feito antes da versão final para validar a ideia de correção de postura pela câmera.

## Funcionalidades

- Tela de aviso inicial, com botão clicável, antes de começar.
- Checagem de posicionamento ("Fique visível na câmera" / "Posição detectada!").
- Vídeo demonstrativo do exercício ao lado da imagem da webcam.
- Detecção de pose com MediaPipe (`pose_landmarker_full.task`, modo vídeo).
- Cálculo da inclinação do tronco (linha pescoço–cintura) e posição do braço.
- Instruções na tela para cada lado ("Levante o braço acima da cabeça", "Incline o corpo para o lado") e troca de lado esquerdo → direito.
- Barra de progresso vertical que enche enquanto a pessoa mantém a posição.
- `Esc` fecha a aplicação.

## Stack

- Python
- OpenCV (janela, webcam, desenho na tela)
- MediaPipe Tasks (`PoseLandmarker`)
- NumPy

## Pré-requisitos

- Python 3.11 ou 3.12
- Webcam

## Como rodar

Rode a partir da raiz do repositório, porque os caminhos (`exercicios/`, `Aviso/`, modelo) são relativos:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate    Linux/macOS: source .venv/bin/activate
pip install opencv-python mediapipe==0.10.14 numpy
python projeto_fisio.py
```

## Testes

Não há testes automatizados (é um protótipo).

## Estrutura

```
.
├── projeto_fisio.py           # janela principal: aviso, webcam, vídeo, instruções e barra de progresso
├── motor_fisio.py             # classe AnalisadorFisio: detecção, pontos do corpo e ângulo de inclinação
├── pose_landmarker_full.task  # modelo do MediaPipe
├── exercicios/                # vídeos e imagens dos exercícios (+ "import cv2.txt", rascunho antigo do código)
└── Aviso/Aviso.png            # imagem da tela de aviso
```

## Status

Protótipo encerrado: a evolução continua em [VidaEmMovimento-IHC](https://github.com/GeovanaBlasius/VidaEmMovimento-IHC). Este repositório fica como registro da primeira versão.

## Autoria

Desenvolvido por [Geovana Blasius](https://github.com/GeovanaBlasius) · Ciência da Computação, IFC Campus Rio do Sul.
