# Redline Pursuit

![Python](https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white)
![Pygame](https://img.shields.io/badge/Pygame-2.6.1-238636)
![SQLite](https://img.shields.io/badge/SQLite-003B57?logo=sqlite&logoColor=white)
![Plataforma](https://img.shields.io/badge/Plataforma-Desktop-555555)

Redline Pursuit é um jogo 2D de perseguição automobilística e corrida desenvolvido em Python. O jogador controla um veículo, desvia de adversários, coleta moedas e tenta sobreviver aos níveis. O jogo oferece modos individuais e multiplayer local, com diferentes estratégias de jogo.

O projeto aplica programação orientada a objetos, gerenciamento de estados, eventos, colisões, renderização gráfica e persistência de dados. É uma evolução do [Chase Race](https://github.com/Renan-302001/Chase-race), preservado em seu próprio repositório como registro da versão inicial.

## Funcionalidades

- Três modos de jogo: individual, Chaser e Racer.
- Multiplayer local para dois jogadores, com controles independentes.
- Dois níveis com cenários em parallax e introduções ilustradas.
- Geração de adversários e moedas durante a partida.
- Sistema de vida, colisões, dano e pontuação.
- Armadilhas no modo Chaser.
- Temporizador de nível, indicador de FPS e HUD.
- Tela de estatísticas entre níveis.
- Tela de Game Over com opção de tentar novamente ou retornar ao menu.
- Ranking local das dez melhores pontuações, armazenadas com SQLite.

## Modos de jogo

| Modo | Descrição |
|---|---|
| **1P** | Modo individual de sobrevivência, movimentação e coleta de moedas. |
| **2P – Chaser** | Dois jogadores enfrentam adversários e podem utilizar armadilhas. |
| **2P – Racer** | Corrida local: ao término do nível, a posição horizontal dos veículos determina o vencedor. |

Cada nível possui duração programada de 30 segundos.

## Controles

| Ação | Jogador 1 | Jogador 2 |
|---|---|---|
| Mover para cima | ↑ | W |
| Mover para baixo | ↓ | S |
| Mover para a esquerda | ← | A |
| Mover para a direita | → | D |
| Lançar armadilha (Chaser) | Ctrl direito | Ctrl esquerdo |

Use as setas para navegar no menu, Enter para selecionar uma opção ou avançar nas telas e Esc para retornar da tela de ranking.

## Tecnologias utilizadas

| Tecnologia | Responsabilidade |
|---|---|
| Python 3.13 | Linguagem de programação e ambiente validado |
| Pygame 2.6.1 | Interface gráfica, renderização, controles, áudio e eventos |
| SQLite / sqlite3 | Persistência local das pontuações |
| Git e GitHub | Versionamento e documentação |

## Como executar

### Pré-requisitos

- Python 3.13 (64 bits recomendado).
- Git.
- Ambiente desktop com suporte gráfico e de áudio.

### 1. Clonar o projeto

```bash
git clone https://github.com/Renan-302001/Redline-Pursuit.git
cd Redline-Pursuit
```

### 2. Configurar o ambiente e iniciar o jogo

Abra o terminal integrado da IDE ou um terminal na raiz do projeto (onde está o arquivo `main.py`).

**Windows — PowerShell**

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

**Linux/macOS**

```bash
python3.13 -m venv .venv
./.venv/bin/python -m pip install -r requirements.txt
./.venv/bin/python main.py
```

Se preferir executar através da IDE, selecione o interpretador Python do ambiente virtual e execute o arquivo `main.py`.

A estrutura deve conter a pasta `asset/` com os recursos originais do jogo. O arquivo local de banco de dados `DBScore` é criado pelo próprio programa conforme necessário e não é versionado.

A execução foi validada no Windows com Python 3.13. A execução nativa em Linux/macOS ainda não foi validada.

## Arquitetura

O projeto organiza as responsabilidades entre entidades, lógica do jogo, interface e persistência.

```text
Redline-Pursuit/
├── asset/
├── code/
│   ├── Const.py             # Configurações e controles
│   ├── Coin.py              # Moedas coletáveis
│   ├── DBProxy.py           # Acesso ao SQLite
│   ├── EntityMediator.py    # Colisões, dano e pontuação
│   ├── GameOver.py          # Tela de derrota
│   ├── LevelStats.py        # Estatísticas dos níveis
│   ├── PlayerShot.py        # Armadilhas
│   ├── backgorund.py        # Cenários em movimento
│   ├── enitity_Factory.py   # Criação de entidades
│   ├── entity.py            # Classe abstrata das entidades
│   ├── game.py              # Fluxo principal
│   ├── level.py             # Loop de jogo e progressão
│   ├── menu.py              # Menu inicial
│   ├── player.py            # Controle dos jogadores
│   ├── police.py            # Adversários
│   ├── score.py             # Registro e exibição de pontuações
│   └── __init__.py
├── main.py
├── requirements.txt
└── .gitignore
```

### Conceitos aplicados

- **Abstração e herança:** a classe abstrata `Entity` concentra características comuns a jogadores, adversários, moedas e cenários.
- **Factory:** `EntityFactory` centraliza a criação das entidades e suas variações por nível e modo.
- **Mediator:** `EntityMediator` coordena interações, colisões, dano e pontuação.
- **Encapsulamento do acesso a dados:** `DBProxy` centraliza as operações SQLite.
- **Loop de jogo:** atualização de eventos, movimento, desenho, colisões e controle do tempo.

```mermaid
flowchart TD
    A[main.py] --> B[Game]
    B --> C[Menu]
    B --> D[Level]
    B --> E[LevelStats]
    B --> F[Score]
    D --> G[EntityFactory]
    D --> H[EntityMediator]
    D --> I[GameOver]
    G --> J[Entidades]
    H --> J
    F --> K[DBProxy]
    K --> L[(SQLite)]
```



## Roadmap

- [ ] Aprimorar a estrutura interna e as convenções de nomes.
- [ ] Expandir os testes automatizados das regras de jogo.
- [ ] Modernizar as interfaces e o gerenciamento de configurações.
- [ ] Aprimorar a geração de desafios e a progressão de dificuldade.
- [ ] Adicionar novos níveis e mecânicas.
- [ ] Preparar uma distribuição executável.

## Autor

**Renan Antônio** — [GitHub](https://github.com/Renan-302001)

Projeto de aprendizado e portfólio de desenvolvimento de software.
