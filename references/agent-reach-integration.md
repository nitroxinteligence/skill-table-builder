# Integracao de Deep Research com Agent-Reach (`Panniantong/Agent-Reach`)

A **Builder Table** pode usar o **Agent-Reach** (`https://github.com/Panniantong/Agent-Reach`) para enriquecer sessoes do conselho com entrevistas recentes de lideres modernos e contexto atualizado de mercado relacionado ao dilema do usuario.

---

## Quando usar Agent-Reach na Builder Table

1. **Lideres Contemporaneos na Mesa**: quando o usuario convoca lideres modernos (ex: Jensen Huang, Satya Nadella, Warren Buffett, Ray Dalio, Naval Ravikant, Luiza Helena Trajano, Cristina Junqueira), pesquisar falas, cartas anuais ou entrevistas recentes no YouTube/Web para manter fidelidade absoluta ao pensamento real deles.
2. **Contexto Real de Mercado**: quando o dilema envolve uma industria especifica (ex: IA, varejo, SaaS, saude, mercado financeiro), buscar dados recentes antes do debate para que os conselhos nao fiquem abstratos.
3. **Verificacao Historica**: confirmar contexto real de fatos historicos ou obras antes de citar um episodio na mesa.

---

## Comandos recomendados

```bash
# Checar disponibilidade do Agent-Reach
agent-reach version
agent-reach doctor --text

# Buscar entrevistas e principios reais de lideres modernos no YouTube
agent-reach youtube search "Jensen Huang management philosophy flat organization" --limit 5
agent-reach youtube search "Ray Dalio radical transparency decision making" --limit 5

# Pesquisar contexto de mercado ou cartas/artigos oficiais
agent-reach web search "Jeff Bezos Type 1 Type 2 decisions shareholder letter" --limit 5
agent-reach read "<URL_DA_CARTA_OU_ENTREVISTA>"
```

## Instalacao oficial (caso nao esteja instalado)

> Atencao: nunca instale o pacote `agent-reach` do PyPI (nao e este projeto). Use sempre o repositorio oficial do GitHub:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
uv tool install https://github.com/Panniantong/Agent-Reach/releases/latest/download/agent-reach.zip
agent-reach setup
```

Ou peca ao agente:
> "Instale o Agent Reach seguindo https://raw.githubusercontent.com/Panniantong/Agent-Reach/main/docs/install.md"
