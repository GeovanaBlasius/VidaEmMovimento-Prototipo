# Vida em Movimento · Protótipo

Primeira versão do Vida em Movimento: exercícios guiados em que a webcam acompanha a postura da pessoa em tempo real. A versão completa está em [VidaEmMovimento-IHC](https://github.com/GeovanaBlasius/VidaEmMovimento-IHC).

**Disciplina:** Interação Humano-Computador  
**Tecnologias:** Python, OpenCV, MediaPipe, NumPy

## Funcionalidades

- Tela de aviso inicial antes de começar o exercício
- Vídeo demonstrativo do exercício ao lado da imagem da webcam
- Detecção de pose com MediaPipe (`pose_landmarker_full.task`)
- Cálculo da inclinação do tronco a partir dos pontos do corpo
- Barra de progresso vertical indicando a execução do movimento

## Estrutura

| Arquivo | Responsabilidade |
|---|---|
| `projeto_fisio.py` | Janela principal, captura da webcam e interface |
| `motor_fisio.py` | Classe `AnalisadorFisio`: extração dos pontos e cálculo de ângulos |
| `exercicios/` | Vídeos e imagens dos exercícios |
| `Aviso/` | Imagem da tela de aviso |

## Como executar

```bash
pip install opencv-python mediapipe numpy
python projeto_fisio.py
```

---

Desenvolvido por [Geovana Blasius](https://github.com/GeovanaBlasius) · Ciência da Computação, IFC Campus Rio do Sul
