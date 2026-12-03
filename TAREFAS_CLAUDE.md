# ROADMAP PRÉ-BETA — RAIDZ

Este documento reúne as 10 frentes prioritárias para preparar o **RAIDZ** para a fase de Beta Fechada.  
**Diretrizes obrigatórias em todas as tarefas:**
- **Identidade Visual:** Estética brutalista/tática (`0px` de borda — sem `UICorner`), fundo escuro (`#0D0F12`), alto contraste e acentos em ciano, magenta e dourado.
- **Segurança & Compliance:** Validações de economia, combate e recompensas sempre no **Servidor (`ServerScriptService`)**. Manter separação estrita entre moeda in-game e moeda premium (sem *Paid Random Items*).
- **Organização:** Atualizar `PROGRESSO.md` ao concluir cada bloco e salvar evidências/prints em `/progresso` quando houver mudanças visuais.

---

## 1. Animações e VFX do Uso das Cartas ✅ (concluído — ver PROGRESSO.md)
Hoje as cartas executam a lógica corretamente, mas carecem de impacto visual e feedback imediato.
- **Objetivo:** Implementar animações de uso (1ª e 3ª pessoa) e efeitos visuais (VFX) replicados para todos os jogadores na partida.
- **Prioridades iniciais:**
  - *Smoke:* Animação de arremesso, trajeto do projétil e expansão volumétrica da fumaça (raio 11, duração 12s).
  - *Dash:* Partículas de rastro/impulso direcional em ciano + leve feedback de câmera.
  - *Pulso PEM:* Onda expansiva eletromagnética (raio 10) com distorção/faíscas nos aparelhos destruídos e jogadores silenciados.
  - Aplicar o mesmo padrão de clareza visual nas demais cartas (*Flash, Chamariz, Cortina Sonora, Adrenalina, Rastro Falso, Gancho Curto, Troca Rápida, Sensor, Mina, Rastreador, Barreira Holográfica*).

## 2. Teste Multiplayer (2 a 10 Jogadores) e Matchmaking Flexível
- **Objetivo:** Garantir sincronização estável em partidas com múltiplos jogadores.
- **Checklist:**
  - Validar animações em 3ª pessoa (tiro, recarga, corrida, uso de cartas e carregamento do item).
  - Validar se as skins equipadas (personagens e armas) estão sendo renderizadas corretamente para os outros jogadores.
  - Ajustar a configuração `JogadoresPorPartida` (que hoje exige 2 fixos) para suportar um **mínimo flexível** (ex: `MinPlayers` configurável para testes/beta e escalando automaticamente até 10 jogadores).

## 3. Equilíbrio da Economia ✅ (aplicado — ver PROPOSTA_ECONOMIA.md)
- **Objetivo:** Estruturar uma tabela de progressão justa e sustentável antes de alterar os valores em produção.
- **Ação esperada do Claude:**
  - Montar uma **proposta de tabela** contendo:
    - Ganho médio por partida (vitória, derrota, extração, abates/assistências) em **Dinheiro/Créditos** e **XP**.
    - Fontes e quantidades de **Gemas** (Passe, missões/marcos, pacotes).
    - Tempo estimado de jogo (em partidas e horas) para comprar cada tier de skin (Comum/Simples, Rara, Épica/Detalhada) e pacotes de cartas.
  - **Importante:** Apresentar a proposta para aprovação antes de aplicar os números finais em `EconomyConfig` e `BattlePassConfig`.

## 4. Redesign do HUD da Partida ✅ (concluído — ver PROGRESSO.md)
- **Objetivo:** Elevar o HUD in-game ao mesmo padrão visual da **Loja**, **Passe** e **Deck** novos.
- **Elementos obrigatórios:**
  - **Kill Feed** com retratos/ícones limpos e leitura rápida de equipe.
  - **Placar (Scoreboard / Tab)** estilizado no padrão brutalista (`0px`).
  - **Indicador de Cartas** (slots ativos, cargas restantes, cooldown visual e destaque para passivas ativas).
  - Manter a tela limpa para não atrapalhar a mira durante tiroteios.

## 5. Áudio e Sons Próprios ✅ (concluído — ver audio/README.md)
- **Objetivo:** Substituir qualquer áudio genérico ou de outros jogos por uma identidade sonora própria do *RAIDZ*.
- **Escopo:**
  - Centralizar todos os IDs em um módulo dedicado (`ReplicatedStorage/Configs/AudioConfig`).
  - Categorias: **Tiros e Recargas**, **Efeitos de Cartas (ativação/impacto)**, **Interface (hover, clique, compra, abertura de pacote, resgate do passe)** e **Música do Lobby**.
  - Garantir volume balanceado e atenuação 3D correta (`RollOffMode`) para sons táticos (passos, tiros, Cortina Sonora e Passos Leves).

## 6. Tutorial Interativo (Partida Guiada Curta) ✅ (concluído — ver PROGRESSO.md)
- **Objetivo:** Criar uma experiência inicial rápida para novos jogadores entenderem o loop principal do *RAIDZ*.
- **Fluxo sugerido:**
  - Ensinar movimentação básica e uso do **Deck / Cartas**.
  - Ensinar o objetivo principal: **roubar/pegar o item e completar a Extração**.
  - Curto, direto e com opção de pular/repetir pelo menu do lobby.

## 7. Ajustes Finais da Loja ✅ (concluído — ver PROGRESSO.md)
- **Objetivo:** Limpar placeholders e padronizar a nomenclatura comercial.
- **Checklist:**
  - Padronizar a exibição de moeda em toda a UI (definir e aplicar consistentemente `$` ou `CR`, sem misturar os dois).
  - Remover os **Mods de exemplo** (`MOD 01` / `MOD 02` placeholder) onde não houver modificações reais cadastradas.
  - Cadastrar os **`ProductId` reais** dos pacotes de Gemas em `EconomyConfig` e validar o fluxo com `MarketplaceService:PromptProductPurchase`.

## 8. Visual do Pavio ✅ (pavio do tempo concluído — o avatar do personagem Pavio segue com o BK)
- **Objetivo:** Implementar e polir o visual do **Pavio** no mapa/interface, garantindo boa leitura de tempo restante, contraste com a iluminação de fim de tarde (*golden hour*) e feedback claro de urgência para ambos os times.

## 9. Sistema de LOD Integrado ao Menu de Gráficos ✅ (concluído — ver PROGRESSO.md)
- **Objetivo:** Otimizar performance para PCs intermediários e fracos sem sacrificar a leitura competitiva.
- **Checklist:**
  - Conectar o controle de **LOD (Level of Detail)** de modelos/props e distância de renderização diretamente ao menu de **Configurações / Gráficos** (junto com os perfis `Alto`, `Médio` e `Desempenho` já previstos no `LightingController`).
  - Garantir que personagens, armas e objetivos nunca percam legibilidade nos perfis mais baixos.

## 10. Logística da Beta Fechada ✅ (concluído — ver BETA.md)
- **Objetivo:** Estruturar o fluxo de operação e coleta de feedback para o teste fechado.
- **Entregáveis:**
  - Estrutura de controle de acesso / **lista de testadores** (whitelist por `UserId` no servidor, com entrega da insígnia de *Beta Tester*).
  - Modelo de **formulário de reporte de bugs** (padronizando categoria, passos para reproduzir, print/vídeo e gravidade).
  - Estrutura sugerida de canais para o **servidor de feedback** (Discord) organizado por: Bugs, Balanceamento de Cartas/Economia, Sugestões e Anúncios de Patch.