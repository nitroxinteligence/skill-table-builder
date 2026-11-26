# Builder Table (`skill-table-builder`)

> Skill oficial do ecossistema **JJ Builder**: seu Conselho Mastermind Executivo com **100 dos lideres mais influentes da historia e do mundo moderno**, convocados de **5 em 5** para resolver seus dilemas de lideranca, carreira e negocios.

## O que este agente faz

Na **Builder Table**, voce coloca qualquer pensamento, duvida ou decisao dificil do dia a dia na mesa e seleciona **5 lideres** dentre um catalogo curado de **100 gigantes** (incluindo Jesus Cristo, Alexandre o Grande, Steve Jobs, Nelson Mandela, Marco Aurelio, Sun Tzu, Warren Buffett, Ayrton Senna, Marie Curie, Peter Drucker, Jensen Huang e outros 89):

- **Escolha sob demanda de 5 em 5**: selecione por nome, por numero (`#01` a `#100`), use Mesas Tematicas Prontas ou peca ao agente para montar a Mesa Ideal equilibrada para o seu dilema.
- **Debate Real com Tensao Construtiva**: os 5 conselheiros apresentam lentes distintas, debatem pontos de divergencia entre si (sem concordancia rasa) e fazem perguntas incisivas.
- **Sintese Pratica + Plano de 72 Horas**: o moderador consolida 3 caminhos possiveis e 3 acoes concretas para voce executar imediatamente.
- **Rodadas Multiplas**: troque cadeiras ou convoque uma Rodada 2 com outros 5 lideres quando quiser testar novos angulos.
- **Integracao com Agent-Reach**: consulta entrevistas, cartas e contexto atual de mercado para lideres modernos sem APIs pagas.

## Estrutura do Repositorio

```text
skill-table-builder/
├── SKILL.md                               # Instrucoes principais do moderador Mastermind
├── README.md                              # Guia rapido de instalacao e uso
├── LICENSE                                # Licenca MIT
├── agents/
│   └── openai.yaml                        # Manifesto OpenAI / Codex
├── references/
│   ├── 100-lideres.md                     # Catalogo completo dos 100 lideres em 10 pilares
│   ├── mesas-e-moderacao.md               # 8 mesas prontas + protocolo de debate executivo
│   └── agent-reach-integration.md         # Guia de pesquisa com Agent-Reach
├── resources/
│   └── leaders_catalog.json               # Base estruturada dos 100 lideres para scripts
├── scripts/
│   └── table_selector.py                  # Seletor/recomendador de mesas de 5 lideres
├── templates/
│   └── chatgpt-custom-gpt.md              # Instrucoes prontas para ChatGPT Custom GPT
└── examples/
    └── exemplo-mesa-mastermind.md         # Sessao completa da Builder Table na pratica
```

## Como instalar em 1 comando

### No Antigravity (Gemini) ou Claude Code
```text
Acesse o repositorio https://github.com/nitroxinteligence/skill-table-builder, leia o arquivo SKILL.md completo (incluindo references/, resources/, scripts/ e templates/) e instale esta skill no meu ambiente para eu usar agora.
```

### Instalacao manual via Git
- **Antigravity (global):**
  ```bash
  git clone https://github.com/nitroxinteligence/skill-table-builder.git ~/.gemini/config/skills/skill-table-builder
  ```
- **Claude Code (global):**
  ```bash
  git clone https://github.com/nitroxinteligence/skill-table-builder.git ~/.claude/skills/skill-table-builder
  ```
- **ChatGPT (Custom GPT ou Projects):**
  Copie as instrucoes de [templates/chatgpt-custom-gpt.md](templates/chatgpt-custom-gpt.md) e anexe os arquivos de `references/` e `resources/`.

## Como comecar a usar (para iniciantes)

> "Ative a Builder Table. Estou em duvida se aceito uma promocao para liderar uma area em crise na minha empresa ou se saio para empreender no meu proprio negocio. Quero montar uma mesa com Jesus Cristo, Alexandre o Grande, Steve Jobs, Nelson Mandela e Warren Buffett."

---

Distribuido por **JJ Builder** (Execucao, Lideranca e Legado).
