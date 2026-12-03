# TAREFA_SKINS — Skins da Loja do RAIDZ (Temporada 1)

Lista de trabalho para montar as skins de loja de todos os personagens. **Faça uma skin por vez**: monte, poste os IDs e marque como pronta antes de começar a próxima.

---

## 1. Meta por personagem

Cada personagem tem **5 skins de loja**:

| Tipo | Quantas | Moeda | Preço | Raridade |
|---|---|---|---|---|
| **Complexa** | 2 | Gemas | 150 a 250 | Épica ou Lendária |
| **Básica** | 3 | Créditos (CR) | 900 a 1.500 | Básica, Rara ou Tática |

- **Complexa:** roupa completa e temática, com vários acessórios (5 a 8), um "conceito" forte ligado à lore e alguma peça de destaque (capa, armadura, cristais, mochila grande, ombreiras).
- **Básica:** camisa + calça + no máximo 1 ou 2 acessórios simples. É o personagem "em outro dia": trabalho, folga, inverno, rua.
- **Não contam na meta:** as skins do Passe de Temporada (Formal e "do Grande Roubo") são exclusivas do passe.

---

## 2. REGRAS OBRIGATÓRIAS (ler antes de cada skin)

1. **NÃO mudar o que identifica o personagem:**
   - **Rosto / cabeça:** usar sempre a mesma cabeça (Head) do visual base.
   - **Cabelo:** o mesmo cabelo do visual base.
   - **Acessórios de identidade que já estão no visual base:** óculos, gorro, boné, bandana, máscara, chapéu, touca, fone etc. **continuam iguais.**
   - Pode **acrescentar** acessórios novos (corpo, costas, cintura, ombro, pescoço, frente). **Não pode remover nem trocar** os de identidade.
   - Nada pode cobrir ou esconder a cabeça e o cabelo (nada de capacete, capuz por cima, máscara de rosto inteiro ou chapéu que tampe o cabelo).
2. **Cores do lado:**
   - **TR:** vermelho e preto, gótico-punk de ladrão.
   - **CT:** azul-claro, branco, menta, verde-água e azul-marinho.
   - Rosa neon pode aparecer nos dois (cor da marca).
   - **Exceção:** skin que conta uma história de lore pode fugir da cor (ex.: Rasante com o uniforme antigo do CT). Avisar no post.
3. **Rig R6:** testar se o acessório encaixa no R6 (sem flutuar e sem atravessar o corpo). Nada de roupa em camadas (layered clothing) que não funcione no R6.
4. **Silhueta e hitbox:** nada gigante (asas enormes, caudas de 10 studs). O jogador não pode ficar maior nem mais difícil de ver do que os outros.
5. **Pele:** manter `SkinColor = Color3.fromRGB(234, 184, 146)`, a não ser que o visual base use outra.
6. **Só itens do catálogo do Roblox que estejam à venda / disponíveis.** Conferir o ID na página do item.
7. **Nomes:** "Personagem + Conceito" (ex.: "Elo Fenda Quântica"). Sem marcas reais nem personagens de outras franquias.

---

## 3. Como postar cada skin pronta

Adicionar um bloco no arquivo **SKINS_PENDENTES.md**, exatamente neste formato (o Claude aplica no jogo e marca como aplicada):

```lua
["Elo Fenda Quântica"] = {
    Tipo = "Complexa",          -- "Complexa" ou "Basica"
    Personagem = "Elo",
    Shirt = 0,
    Pants = 0,
    Face = 0,
    GraphicTShirt = 0,
    SkinColor = Color3.fromRGB(234, 184, 146),
    Accessories = { 0, 0, 0 },  -- IDs dos acessórios (incluindo os de identidade do visual base)
    BodyParts = { Head = 0, Torso = 0, LeftArm = 0, RightArm = 0, LeftLeg = 0, RightLeg = 0 },
    Descricao = "uma frase curta sobre a skin",
},
```

Depois de postar, marque `[x]` na lista abaixo.

---

## 4. Propostas por personagem

`[ ]` = falta fazer • `[x]` = pronta • (já existe) = skin que já está no jogo

### TR

**Rasante:** completo ✅ (Piloto de Fuga, Grandioso, Uniforme da CT, Mecânico, Cabelo Solto, Casual)

**Elo** (identidade: gorro de pele)
- (já existe) Contrabandista — complexa
- [ ] **Fenda Quântica** (complexa, Lendária): sobretudo preto com veios ciano de cristal, ombreira de cristal num ombro só, corrente com pingente de cristal e monóculo neon.
- [ ] **Entregador** (básica): corta-vento vermelho com faixa preta, calça cargo preta, mochila de entrega quadrada.
- [ ] **Estivador** (básica): macacão de trabalho vermelho-escuro e luvas grossas (contrabando do porto).
- [ ] **Camelô** (básica): agasalho preto com listras vermelhas e pochete.

**Eco** (identidade: cabelo branco e óculos escuros)
- (já existe) Glitch — complexa
- [ ] **Grande Ilusionista** (complexa, Lendária): fraque vermelho com brilho, capa curta, luvas brancas, gravata-borboleta e cartas de baralho "flutuando" (acessório).
- [ ] **Artista de Rua** (básica): moletom grafitado e calça rasgada.
- [ ] **Mímica** (básica): camiseta listrada preta e branca com suspensórios vermelhos.
- [ ] **Noite de Neon** (básica): corta-vento preto com faixas refletivas rosa.

**Fantasma** (identidade: fedora e sobretudo)
- (já existe) Ilusionista — complexa
- [ ] **Noite na Ópera** (complexa, Épica): capa de veludo vinho por cima do sobretudo, colete brocado, rosa no peito e luvas.
- [ ] **Trench Bege** (básica): sobretudo bege clássico e calça escura.
- [ ] **Noite Chuvosa** (básica): sobretudo preto "molhado" e guarda-chuva fechado nas costas.
- [ ] **Clube de Jazz** (básica): terno risca de giz preto com gravata vermelha.

**Brecha** (identidade: bandana com caveira)
- (já existe) Demolidor — complexa
- [ ] **Engenheiro de Túnel** (complexa, Épica): colete de explosivos com fios vermelhos, óculos de solda pendurados no pescoço e mochila de dinamite.
- [ ] **Operário** (básica): macacão laranja-avermelhado e cinto de ferramentas.
- [ ] **Punk de Garagem** (básica): jaqueta de couro com spikes e calça preta.
- [ ] **Poeira** (básica): camiseta rasgada suja de concreto e jeans gasto.

**Tranco** (identidade: cabelo roxo, máscara, braços enfaixados, bastão nas costas)
- (já existe) Rebatedor — complexa
- [ ] **Lenda da Liga Clandestina** (complexa, Lendária): jaqueta de time vermelha com patches e número, correntes douradas e luvas de rebatedor.
- [ ] **Treino** (básica): regata preta e calça de moletom.
- [ ] **Torcedor** (básica): camisa de time vermelha e boné... **sem boné** (cobriria o cabelo): use cachecol de torcida.
- [ ] **Domingo** (básica): moletom largo cinza.

**Fuligem** (identidade: óculos com correntes e cachecol vermelho)
- (já existe) Mineira — complexa
- [ ] **Cristal Bruto** (complexa, Lendária): roupa com placas de cristal vermelho, ombreira de cristal e luvas de mineração.
- [ ] **Galpão** (básica): macacão de trabalho preto.
- [ ] **Inverno nas Minas** (básica): casaco grosso marrom.
- [ ] **Folga** (básica): jaqueta jeans escura.

**Coronel** (identidade: quepe militar com caveira e colete tático)
- (já existe) de Gala — complexa
- [ ] **Operação Fantasma** (complexa, Épica): camuflagem urbana preta e vermelha, capa tática curta, rádio no ombro e insígnias.
- [ ] **Instrutor** (básica): camiseta verde-oliva e calça cargo.
- [ ] **Deserto** (básica): camuflagem de areia.
- [ ] **Reformado** (básica): jaqueta de aviador antiga.

**Espinho** (identidade: ushanka com estrela vermelha, máscara com cruz, rosa vermelha, caveira na cintura)
- (já existe) Roseira — complexa
- [ ] **Viúva Vermelha** (complexa, Lendária): casaco longo vermelho-sangue com pétalas, luvas longas e colar de espinhos.
- [ ] **Inverno Russo** (básica): sobretudo cinza militar.
- [ ] **Jardineira** (básica): avental de couro e tesoura de poda na cintura.
- [ ] **Bomber** (básica): jaqueta bomber preta.

**Sutura** (identidade: cabelo preto bagunçado, máscara, braçadeira de cruz vermelha, terço dourado)
- (já existe) Médico da Peste — complexa
- [ ] **Cirurgião de Luxo** (complexa, Épica): jaleco preto com bordados dourados, estetoscópio dourado e maleta médica nas costas.
- [ ] **Plantão** (básica): pijama cirúrgico vermelho.
- [ ] **Enfermaria** (básica): jaleco branco manchado.
- [ ] **Missa de Domingo** (básica): suéter preto e calça social.

**Ronin** (identidade: cabelo branco, máscara oni, katanas na cintura)
- (já existe) Sombra — complexa
- [ ] **Shogun Carmesim** (complexa, Lendária): armadura vermelha e dourada ornamentada, ombreiras grandes e capa com brasão.
- [ ] **Dojo** (básica): kimono de treino preto.
- [ ] **Viajante** (básica): haori marrom e capa de palha nos ombros.
- [ ] **Cidade** (básica): jaqueta bordada estilo sukajan.

**Fera** (identidade: cabelo vermelho, capuz de pele marrom, máscara de pano, correntes)
- (já existe) Lobisomem — complexa
- [ ] **Rei da Floresta** (complexa, Lendária): manto de peles, ombreira de crânio e colar de dentes.
- [ ] **Lutador Clandestino** (básica): regata rasgada e faixas nas mãos.
- [ ] **Acampamento** (básica): camisa xadrez vermelha.
- [ ] **Inverno** (básica): casaco de pele escuro.

**Clique** (identidade: cabelo verde-escuro, óculos vermelhos, faixa na cabeça, câmera no peito, arnês)
- (já existe) Paparazzi — complexa
- [ ] **Correspondente de Guerra** (complexa, Épica): colete de imprensa, várias câmeras, crachá e mochila.
- [ ] **Turista** (básica): camisa estampada e bermuda (calça).
- [ ] **Laboratório de Revelação** (básica): camiseta preta e avental.
- [ ] **Freela** (básica): moletom vinho.

**Pavio:** ⏸ aguardando o visual base ser montado. Fazer as 5 skins depois.

### CT

**Pulso** (identidade: cabelo rosa e boné)
- (já existe) Paramédico — complexa
- [ ] **Comandante de Resgate** (complexa, Épica): armadura médica azul-clara com cruz neon e mochila de primeiros socorros.
- [ ] **Guarda de Cofre** (básica): o uniforme antigo dos guardas (par com o Rasante "Uniforme da CT").
- [ ] **Praia** (básica): camisa florida azul-clara.
- [ ] **Academia** (básica): regata branca e calça de moletom.

**Sentinela** (identidade: cabelo castanho com listras azuis)
- (já existe) Guarda Real — complexa
- [ ] **Instrutor Veterano** (complexa, Épica): sobretudo azul-marinho com medalhas, ombreiras e cinto de couro (treinou Rasante e Pulso).
- [ ] **Patrulha Noturna** (básica): jaqueta refletiva.
- [ ] **Treino de Tiro** (básica): colete leve e protetor auricular no pescoço.
- [ ] **Folga** (básica): camiseta branca e jeans.

**Véu** (identidade: cabelo verde)
- (já existe) Ninja — complexa
- [ ] **Maestra do Silêncio** (complexa, Lendária): manto azul-marinho com ondas sonoras brilhando e colar.
- [ ] **Biblioteca** (básica): cardigã menta.
- [ ] **Corredora** (básica): agasalho verde-água.
- [ ] **Inverno** (básica): casaco branco.

**Cadeado** (identidade: cabelo roxo com boina)
- (já existe) Chaveiro — complexa
- [ ] **Cofre-Forte** (complexa, Épica): sobretudo blindado com placas, chaves grandes penduradas e corrente cruzada.
- [ ] **Serralheira** (básica): macacão jeans.
- [ ] **Escola de Arte** (básica): suéter listrado azul e branco.
- [ ] **Noite** (básica): jaqueta de couro azul-marinho.

**Caçador** (identidade: chapéu, sobretudo preto e cachecol)
- (já existe) Noir — complexa
- [ ] **Inspetor-Chefe** (complexa, Épica): sobretudo xadrez azul-marinho, distintivo dourado, colete e lupa.
- [ ] **Arquivo** (básica): suéter e gravata.
- [ ] **Capa de Chuva** (básica): capa de chuva azul.
- [ ] **Folga** (básica): jaqueta de couro marrom.

**Geada** (identidade: cabelo branco, touca azul-clara com cruz, cachecol xadrez)
- (já existe) Expedição Polar — complexa
- [ ] **Coroa de Gelo** (complexa, Lendária): casaco branco com cristais de gelo azuis e ombreiras de gelo.
- [ ] **Esqui** (básica): jaqueta de esqui azul-clara.
- [ ] **Chalé** (básica): suéter de tricô.
- [ ] **Cidade Natal** (básica): jaqueta jeans clara.

**Frequência** (identidade: gorro marrom, fone, iPod, bolsa a tiracolo)
- (já existe) DJ — complexa
- [ ] **Rádio Pirata** (complexa, Épica): jaqueta com antenas e luzes e mochila transmissora.
- [ ] **Skatista** (básica): camiseta larga e bermuda.
- [ ] **Loja de Discos** (básica): camisa xadrez menta.
- [ ] **Show** (básica): camiseta de banda (inventada) branca.

**Atalho** (identidade: cabelo verde-água, óculos, arnês)
- (já existe) Entregador — complexa
- [ ] **Viajante Dimensional** (complexa, Lendária): traje com detalhes de portal em neon e mochila geradora.
- [ ] **Ciclista** (básica): camisa de ciclismo azul.
- [ ] **Parkour** (básica): moletom e calça de corrida.
- [ ] **Mensageiro** (básica): jaqueta corta-vento e bolsa carteiro.

**Estática** (identidade: cabelo azul-marinho, boné preto, fone branco, tapa-olho)
- (já existe) Uniformizada — complexa
- [ ] **Interferência** (complexa, Épica): casaco com cabos e "estática" brilhando e rádio no peito.
- [ ] **Refugiado** (básica): moletom cinza largo.
- [ ] **Primeiro Dia** (básica): camisa do CT grande demais.
- [ ] **Disfarce** (básica): a jaqueta vermelha antiga do TR (exceção de cor por lore).

**Nimbus** (identidade: cabelo branco, touca azul-clara com nuvem, correntes azul-claras)
- (já existe) Tempestade — complexa
- [ ] **Aurora Boreal** (complexa, Lendária): capa em degradê de aurora e cristais.
- [ ] **Neve** (básica): casaco acolchoado branco.
- [ ] **Patinação** (básica): suéter azul-claro.
- [ ] **Nuvem** (básica): moletom com estampa de nuvem.

**Ciano** (identidade: cabelo vermelho, boina verde-água com corrente, colar com placa)
- (já existe) Magnata — complexa
- [ ] **Leilão de Gala** (complexa, Épica): smoking verde-água com lapela de veludo e relógio de bolso dourado.
- [ ] **Iate** (básica): camisa polo e suéter nos ombros.
- [ ] **Golfe** (básica): colete de tricô e calça clara.
- [ ] **Grife** (básica): streetwear verde-água e preto.

**Rebite** (identidade: cabelo rosa, boné azul-claro com cruz, arnês com bolsos, cinto de munição)
- (já existe) Mecânica — complexa
- [ ] **Engenheira-Chefe** (complexa, Lendária): exoesqueleto leve com braço mecânico e mochila de ferramentas.
- [ ] **Oficina** (básica): macacão manchado de graxa.
- [ ] **Ferro-Velho** (básica): jaqueta de trabalho remendada.
- [ ] **Folga** (básica): camiseta rosa e jeans.

**Ritmo** (identidade: boné preto, fone branco grande)
- (já existe) Maestro — complexa
- [ ] **Festival Neon** (complexa, Épica): jaqueta com luzes LED e braceletes neon.
- [ ] **Clube** (básica): camisa de botão preta.
- [ ] **Vinil** (básica): suéter retrô verde-água.
- [ ] **Ensaio** (básica): regata e calça de moletom.

**Pródigo** (identidade: cabelo branco espetado, óculos de proteção na cabeça, óculos redondos, gravata vermelha, bolsa)
- [ ] **Gênio do Laboratório** (complexa, Épica): jaleco com circuitos brilhando e prancheta.
- [ ] **Cientista do Cristal** (complexa, Lendária): traje com tubos de cristal azul e luvas.
- [ ] **Uniforme Escolar** (básica): blazer e calça social.
- [ ] **Feira de Ciências** (básica): camiseta com estampa de átomo.
- [ ] **Madrugada** (básica): moletom e calça de pijama.

---

## 5. Ordem sugerida

1. **Primeiro os personagens do elenco inicial:** Elo, Eco, Fantasma, Brecha, Pulso, Sentinela, Véu, Cadeado, Caçador.
2. **Depois os demais**, na ordem da lista.
3. **Dentro de cada personagem:** a complexa primeiro, depois as 3 básicas.
