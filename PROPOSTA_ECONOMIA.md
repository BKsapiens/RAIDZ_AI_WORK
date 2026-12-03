# PROPOSTA DE ECONOMIA — RAIDZ (Tarefa 3)

> **Status: ✅ APROVADO E APLICADO (03/12/2026).** Developer Products criados: 3739036850 (200), 3739036917 (500), 3739036928 (1.320), 3739036940 (3.000).
> Depois de aprovado, o Claude aplica em `EconomiaOffGameConfig`, `BattlePassConfig`, `SkinsConfig` e `EconomyConfig`.

## Premissas usadas nas contas

- **Partida:** melhor de 5 (3 vitórias), com média de ~4,2 rounds. Cada round tem 20s de compra + 180s de jogo + 6s de fim, o que dá **~15 min por partida, ou 4 partidas por hora**.
- **Jogador médio:** vence 50% das partidas. Por partida faz 4 abates, 2 assistências, 1 extração e é MVP 1 a cada 5 partidas.
- **Temporada:** 8 semanas.
- **Jogador regular:** ~30 min por dia (2 partidas) + contratos diários. **Jogador casual:** ~3 partidas por semana.

---

## 1. Como está HOJE

| Fonte | Créditos (CR) | XP |
|---|---|---|
| Partida vencida (média) | ~299 | ~474 |
| Partida perdida (média) | ~191 | ~324 |
| **Média por partida** | **~245** | **~399** |
| **Por hora de jogo** | **~980** | **~1.600** |
| 3 contratos diários | ~435 por dia | ~520 por dia |
| 3 contratos semanais | ~1.650 por semana | ~1.950 por semana |

| Gasto | Preço atual | Tempo (jogador regular) |
|---|---|---|
| Skin básica (Créditos) | 900 a 1.500 CR | **~1 dia** |
| Pacote Padrão / Raro / Épico | 350 / 700 / 1.350 CR | horas |
| Passe completo (30 níveis × 1.000 XP = 30.000 XP) | — | **~2,7 semanas** |
| Skin complexa (Gemas) | 150 a 250 ◆ | **impossível sem pagar** (jogador grátis ganha só 50 ◆ por temporada) |

### Problemas encontrados

1. **O passe acaba rápido demais.** O jogador regular termina os 30 níveis em menos de 3 semanas, numa temporada de 8, e passa 5 semanas sem nada para fazer.
2. **As skins de Créditos estão baratas.** Saem ~8.000 CR por semana, o que compra 6 a 8 skins básicas, e a coleção perde valor rápido.
3. **O jogador grátis nunca chega a uma skin de Gemas.** Isso é normal em jogos free-to-play, mas um pouco de Gemas grátis segura o jogador e mostra a loja premium para ele.
4. **Os pacotes de Gemas ainda não têm preço em Robux.**

---

## 2. PROPOSTA

### 2.1 Ganhos por partida (pequeno ajuste)

| Campo | Hoje | Proposta | Por quê |
|---|---|---|---|
| Vitória | 180 | **200** | |
| Empate | 120 | **140** | |
| Derrota | 80 | **110** | Perder dói menos, o que segura o jogador novo |
| Por abate | 15 | **12** | Menos recompensa para quem só busca abate |
| Por assistência | 8 | 8 | |
| Por extração | 35 | **40** | Valoriza o objetivo do modo |
| MVP | 40 | 50 | |
| **Média por partida** | ~245 | **~258** | Quase igual, mas premia mais o objetivo |

O XP por partida fica igual.

### 2.2 Passe de Temporada: mais XP por nível

| Campo | Hoje | Proposta |
|---|---|---|
| `XPPerLevel` | 1.000 | **2.000** (60.000 no total) |

| Perfil | Hoje | Com a proposta |
|---|---|---|
| Regular (30 min/dia + diários) | ~2,7 semanas | **~4,5 semanas** ✅ |
| Dedicado (1h+/dia) | ~1,5 semana | ~3 semanas |
| Casual (3 partidas/semana + semanais) | ~9,5 semanas | ~14 semanas ⚠️ |

*(As contas acima já incluem o novo **bônus da primeira vitória do dia: +400 XP**, só XP e nada de moeda.)*

O casual não completa os 30 níveis, o que é normal em passes de temporada. Ele ainda chega ao **nível ~17**, que já passa as skins grátis do nível 8 e a do Marco 10. Se você quiser que o casual chegue mais longe, a alternativa é **1.600 XP por nível**: aí o regular termina em ~3,6 semanas e o casual em ~11.

### 2.3 Preços das skins de Créditos

| Raridade (`SkinsConfig`) | Hoje | Proposta | Tempo (regular) |
|---|---|---|---|
| Básica | 900 | **1.200 CR** | ~1,5 dia |
| Rara | 1.200 | **1.800 CR** | ~2 dias |
| Tática | 1.500 | **2.500 CR** | ~3 dias |

Os pacotes de cartas continuam em **350 / 700 / 1.350 CR**, porque as cartas são progressão de gameplay e não devem demorar.

### 2.4 Gemas grátis (sem pagar)

| Fonte | Gemas |
|---|---|
| Cada contrato **semanal** concluído | **+10 ◆** (máx. 30 por semana) |
| Trilha grátis do passe (nível 29, já existe) | 50 ◆ |
| **Total por temporada (8 semanas)** | **~290 ◆**, o suficiente para **1 skin complexa por temporada** |

O passe premium devolve 550 ◆ na trilha paga e custa 500 ◆. Quem compra uma vez consegue pagar o próximo, como já está configurado hoje, e isso fica como está.

### 2.5 Pacotes de Gemas em Robux

> **Atualizado em 03/12 (pedido do BK, opção "meio-termo"):** os preços baixaram. Agora uma skin de Gemas sai por ~100–160 Robux e o Passe por ~300.

| Pacote | Gemas | Bônus | Total | Preço sugerido |
|---|---|---|---|---|
| gemas_200 | 200 | — | 200 | ~~199~~ **129 Robux** |
| gemas_500 | 500 | — | 500 | ~~449~~ **299 Robux** |
| gemas_1200 | 1.200 | +10% | 1.320 | ~~949~~ **599 Robux** |
| gemas_2500 | 2.500 | +20% | 3.000 | ~~1.899~~ **1.199 Robux** |

Por referência: uma skin complexa de 150 a 250 ◆ custa ~150 a 250 R$, e o passe (500 ◆) sai por ~449 R$.

**Ação do BK:** criar os 4 Developer Products no Creator Hub com esses preços e me passar os IDs. Eu coloco em `EconomyConfig.PacotesGemas`.

### 2.6 Regras de compliance (já valem, só reforçando)

- Gemas **nunca** compram pacotes de cartas (sem item aleatório pago).
- A trilha paga do passe só tem skins, cosméticos e Gemas, sem CR e sem pacotes.
- Todo pagamento é calculado e validado no servidor.

---

## 3. O que preciso que você responda

1. Aprova os **ganhos por partida (2.1)**? sim / não / ajustar
2. Aprova o **passe com 2.000 XP por nível + bônus da primeira vitória do dia (2.2)**?
3. Aprova os **novos preços das skins de Créditos (2.3)**? Isso também muda o preço das 3 skins básicas do Rasante que já estão no jogo.
4. Aprova as **Gemas grátis nos contratos semanais (2.4)**?
5. Aprova os **preços em Robux (2.5)**? Se sim, me mande os 4 ProductIds quando criar.
