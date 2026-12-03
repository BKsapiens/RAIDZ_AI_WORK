# BETA FECHADA — RAIDZ

Guia de operação da beta fechada: quem entra, como os bugs chegam até a equipe e como organizar o Discord.

---

## 1. Lista de testadores (whitelist)

A lista fica em **`ServerStorage/BetaConfig`**, só no servidor (o cliente não consegue ler).

```lua
Ativo = false,           -- mude pra true quando abrir a beta e publicar
Testadores = {
    3696872042, -- BK (dono)
    123456789,  -- nome do testador
},
```

- Com **`Ativo = true`**, quem não está na lista é desconectado e vê: *"RAIDZ está em BETA FECHADA. Peça acesso no Discord oficial do jogo."*
- O **dono do jogo** e o **Studio** sempre entram.
- Todo testador que entra ganha a insígnia **BETA TESTER** no perfil (`CosmeticosDesbloqueados.badge_beta_tester`). Ela fica salva pra sempre, então quem testou a beta guarda a insígnia depois do lançamento.
- O UserId aparece no link do perfil do Roblox: `roblox.com/users/`**`123456789`**`/profile`.
- Depois de editar a lista: **salve** e **publique** (File → Publish to Roblox). Servidores que já estão abertos continuam com a lista antiga até fechar.

---

## 2. Reportes dentro do jogo (F8)

- **F8** (no lobby ou na partida) ou **Tab → REPORTAR BUG** abre o formulário.
- **Campos:** categoria (Bug / Balanceamento / Sugestão), gravidade (Baixa / Média / Alta / Trava o jogo), o que aconteceu e os passos pra reproduzir.
- **Vai junto automaticamente:** modo, fase do round, personagem, versão do place, plataforma (PC / celular / console), FPS e ID do servidor.
- **Limite:** 3 reportes a cada 10 minutos por jogador, com até 800 letras por campo.
- **Onde fica salvo:** DataStore **`RAIDZ_Reportes_v1`**, com chave `timestamp_userId`.

### Como ler os reportes (Studio → View → Command Bar, com o jogo parado ou rodando)

```lua
local ds = game:GetService("DataStoreService"):GetDataStore("RAIDZ_Reportes_v1")
local pages = ds:ListKeysAsync()
while true do
    for _, k in pages:GetCurrentPage() do
        local r = ds:GetAsync(k.KeyName)
        print(os.date("%d/%m %H:%M", r.quando), r.categoria, r.gravidade, r.nome, r.modo, r.personagem, "|", r.descricao, "| passos:", r.passos)
    end
    if pages.IsFinished then break end
    pages:AdvanceToNextPageAsync()
end
```

Pra apagar um reporte resolvido: `ds:RemoveAsync("CHAVE")`.

---

## 3. Modelo de reporte (pro Discord / formulário externo)

Pinar no canal `#bugs`:

```
**Categoria:** Bug / Balanceamento / Sugestão
**Gravidade:** Baixa / Média / Alta / Trava o jogo
**Onde:** Lobby / Partida (Casual, Treino, Tutorial, Sala) — mapa e área (ex.: Interior do Banco)
**Personagem e cartas:** (ex.: Elo • Smoke, Dash, PEM)
**O que aconteceu:**
**O que deveria acontecer:**
**Passos pra reproduzir:**
1.
2.
3.
**Acontece sempre?** Sim / Às vezes / Só uma vez
**Plataforma:** PC / Celular / Console • FPS aproximado:
**Print ou vídeo:** (anexe aqui)
```

**Gravidade (como a equipe prioriza):**

| Gravidade | Exemplo | Prazo |
|---|---|---|
| **Trava o jogo** | Partida não começa, perde progresso, crash | mesmo dia |
| **Alta** | Carta ou arma quebrada, tiro não conta, dá pra atravessar parede | próxima atualização |
| **Média** | Visual errado, texto cortado, som faltando | quando der |
| **Baixa** | Detalhe, sugestão de polimento | backlog |

---

## 4. Estrutura do servidor de feedback (Discord)

```
📢 INFORMAÇÕES
  #boas-vindas         regras, como entrar na beta, como pegar o cargo
  #anuncios            novidades e datas de teste
  #notas-de-patch      o que mudou em cada atualização (o Claude escreve a partir do PROGRESSO.md)

🧪 BETA
  #como-testar         o que testar nesta semana (lista curta)
  #bugs                só reportes no modelo acima (thread por bug)
  #balanceamento       cartas, personagens, armas, economia
  #sugestoes           ideias de modos, cartas, skins
  #prints-e-clipes     melhores jogadas e vídeos de bug

💬 COMUNIDADE
  #geral
  #procurar-time       montar grupo pra jogar
  #fan-art

🔒 EQUIPE (só dev)
  #triagem             bugs confirmados, quem pega cada um
  #reportes-do-jogo    resumo dos reportes F8 (colado da Command Bar)
```

**Cargos:** `@Dev` · `@Beta Tester` (quem está na whitelist) · `@Visitante`.
**Regras do #bugs:** um bug por mensagem, sempre no modelo, procure antes se alguém já reportou e reaja com 👍 em vez de repetir.

---

## 5. Checklist pra abrir a beta

- [ ] Coletar os UserIds dos testadores e colar em `BetaConfig.Testadores`
- [ ] `BetaConfig.Ativo = true`
- [ ] Publicar o place (File → Publish)
- [ ] Testar com uma conta **fora** da lista (precisa ser desconectada)
- [ ] Criar o Discord com a estrutura acima e pinar o modelo de reporte
- [ ] Postar em `#como-testar` o foco da 1ª semana: tutorial, partida Casual 2–10 jogadores, cartas, loja e passe
