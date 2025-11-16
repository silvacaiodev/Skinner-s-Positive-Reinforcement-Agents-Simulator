# 🤖 Simulador de Condicionamento Operante (Skinner-Box Sim)

Um laboratório de psicologia em Python que simula os princípios de condicionamento operante de B.F. Skinner. Teste os efeitos de diferentes esquemas de reforço em agentes de IA ou sinta-os você mesmo no modo interativo.

![](https://i.imgur.com/8QoO3uS.png) ---

## 🎯 Sobre o Projeto

Este projeto é uma ferramenta pedagógica interativa, construída em Python com Tkinter, baseada na proposta de unir Psicologia (Behaviorismo) e Programação.

O objetivo é demonstrar visualmente como diferentes **esquemas de reforço** (imediato, atrasado e ausente) afetam a aquisição e a extinção de um comportamento. A simulação permite que o usuário assuma o papel de sujeito (no Modo Manual) ou de experimentador (no Modo Automático), observando "personalidades" de IA reagirem aos estímulos.

---

## ✨ Funcionalidades

* **Dois Modos de Operação:**
    * **Modo Manual:** Permite que um usuário humano interaja com o sistema e sinta os efeitos psicológicos de cada tipo de reforço.
    * **Modo Automático:** Executa um experimento completo, testando um agente de IA em todos os três esquemas de reforço e apresentando um ranking de eficácia.
* **Múltiplos Agentes de IA:** Simule diferentes "personalidades" baseadas em conceitos psicológicos (Teimoso, Supersticioso, etc.).
* **Configuração de Experimento:** No Modo Automático, configure o número de rodadas e a velocidade da simulação.
* **Feedback Visual Claro:** A interface do modo automático possui um indicador de "pulso" para mostrar que a simulação está ativa, mesmo em velocidades rápidas.
* **Interface de Resultados Integrada:** Os resultados do experimento são exibidos de forma clara na própria janela da simulação, em vez de pop-ups.
* **Simulação Psicológica Fiel:**
    * O modo "atrasado" manual simula a confusão ao apresentar o feedback da ação anterior apenas no estímulo seguinte.
    * O modo manual possui um toggle para "Ocultar Pontuação", essencial para simular a extinção (reforço ausente).

---

## ⚙️ Como Funciona

### Modo Manual (Interativo)

Neste modo, o usuário é o sujeito do experimento.
1.  Você escolhe um dos três esquemas de reforço (imediato, atrasado, ausente).
2.  A cada "Estímulo Apresentado", você deve decidir entre "Executar Ação" ou "Não Executar Ação".
3.  O sistema fornecerá (ou não) o feedback e a pontuação de acordo com o esquema escolhido, permitindo que você *sinta* qual deles é mais eficaz para o aprendizado.

### Modo Automático (Experimento)

Neste modo, você é o cientista.
1.  Você seleciona um **Agente (IA)** para ser seu sujeito.
2.  Você define o **número de rodadas** e a **velocidade** da simulação.
3.  O sistema irá, automaticamente:
    * Executar a simulação completa no modo **Imediato** e salvar a pontuação.
    * Limpar e executar a simulação no modo **Atrasado** e salvar a pontuação.
    * Limpar e executar a simulação no modo **Ausente** e salvar a pontuação.
4.  Ao final, a tela é limpa e um **Ranking de Resultados** é exibido, mostrando qual esquema de reforço foi mais eficaz para aquele agente específico.

---

## 🤖 Os Agentes (Personalidades de IA)

O núcleo do experimento automático são os diferentes perfis de aprendizado dos agentes:

* **Agente Aprendiz (Equilibrado):** O agente padrão. Aprende com reforço positivo e negativo de forma linear, ajustando seus pesos de decisão a uma taxa normal.
* **Agente Teimoso (Resiliente):** Simula um comportamento com alta resistência à extinção. Ele começa "treinado" (alta tendência a executar) e sua taxa de aprendizado com o fracasso é muito baixa.
* **Agente Supersticioso (Sugestionável):** Simula o "comportamento supersticioso" de Skinner. Na maioria das vezes, ele aprende corretamente, mas há uma pequena chance (25%) de ele aprender a lição errada (ex: ser punido e *aumentar* a chance de repetir a ação).
* **Agente Surto de Extinção (Frustrado):** Simula o "extinction burst". Ele começa "treinado". Nas primeiras vezes que falha, sua "frustração" o faz tentar *com mais intensidade* (aumentando o peso da ação), antes de finalmente "desistir" e começar a aprender a extinção.
* **Agente Aleatório (Controle):** Não possui lógica de aprendizado. Suas escolhas são 50/50. Serve como linha de base para o experimento.

---

## 🚀 Como Executar

Este projeto foi escrito em Python 3 e usa apenas bibliotecas padrão.

1.  Clone este repositório:
    ```bash
    git clone [https://github.com/silvacaiodev/Skinner-s-Positive-Reinforcement-Agents-Simulator.git](https://github.com/silvacaiodev/Skinner-s-Positive-Reinforcement-Agents-Simulator.git)
    ```
2.  Navegue até o diretório do projeto:
    ```bash
    cd seu-repositorio
    ```
3.  Execute o script principal:
    ```bash
    python simulador_skinner.py
    ```
    *(Nota: O nome do arquivo .py pode variar)*

---

## 🛠️ Tecnologias Utilizadas

* **Python 3:** Linguagem principal.
* **Tkinter:** Biblioteca padrão do Python para a criação da Interface Gráfica (GUI).

---

## 📄 Licença

Distribuído sob a licença MIT. Veja `LICENSE.txt` para mais informações.