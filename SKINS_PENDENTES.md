# SKINS_PENDENTES — Skins Prontas para Integração na Loja (RAIDZ)

> **Integradas pelo Claude em 03/12:** Eco, Elo, Fantasma, Brecha, Pulso e Sentinela (24 skins), em `ReplicatedStorage/Configs/SkinsConfig`. Preços: complexas por Gemas (Lendária 250, Épica 180); básicas por Créditos (Tática 2.500, Rara 1.800, Básica 1.200). Os tipos de acessório foram conferidos no catálogo. Novos lotes: adicione com `[PENDENTE]`.

Este arquivo reúne os lotes de skins finalizados no **Catalog Creator** (salvos em suas respectivas pastas e verificados em Rig R6, todos os itens à venda no catálogo) prontos para o Claude integrar em `ReplicatedStorage/Configs/SkinsConfig`.

---

## [INTEGRADO] Eco Skins

> Pasta no Catalog Creator: `Eco Skins` (4 skins concluídas; somadas à `Eco Glitch` já existente = 5/5 skins de loja completas).
> Todos os itens novos conferidos (`IsForSale = true`), compatíveis com Rig R6 (sem layered clothing) e preservando integralmente a identidade base da Eco (`Head = 82113642404818`, `Hair = 16200202276`, óculos escuros `129703155646269`, bandagem facial `118576934068135` e videiras no ombro `139364580058442`).

```lua
["Eco Grande Ilusionista"] = {
    Tipo = "Complexa",
    Personagem = "Eco",
    Shirt = 83747308128709,
    Pants = 11372748384,
    Face = 0,
    GraphicTShirt = 0,
    SkinColor = Color3.fromRGB(234, 184, 146),
    Accessories = { 129703155646269, 16200202276, 139364580058442, 118576934068135, 139285431742176, 118281811473293, 134638895546919 },
    -- Tipos: {129703155646269,"Hat"}, {16200202276,"Hair"}, {139364580058442,"Shoulder"}, {118576934068135,"Face"}, {139285431742176,"Back"}, {118281811473293,"Back"}, {134638895546919,"Front"}
    BodyParts = { Head = 82113642404818, Torso = 0, LeftArm = 0, RightArm = 0, LeftLeg = 0, RightLeg = 0 },
    Descricao = "Fraque vermelho brilhante com luvas brancas, capa curta preta, gravata-borboleta e cartas de baralho flutuantes.",
},

["Eco Artista de Rua"] = {
    Tipo = "Basica",
    Personagem = "Eco",
    Shirt = 103164226196110,
    Pants = 120410196702949,
    Face = 0,
    GraphicTShirt = 0,
    SkinColor = Color3.fromRGB(234, 184, 146),
    Accessories = { 129703155646269, 16200202276, 139364580058442, 118576934068135, 90798043509808 },
    -- Tipos: {129703155646269,"Hat"}, {16200202276,"Hair"}, {139364580058442,"Shoulder"}, {118576934068135,"Face"}, {90798043509808,"Waist"}
    BodyParts = { Head = 82113642404818, Torso = 0, LeftArm = 0, RightArm = 0, LeftLeg = 0, RightLeg = 0 },
    Descricao = "Moletom grafitado vermelho e preto, jeans preto rasgado e latas de spray na cintura.",
},

["Eco Mímica"] = {
    Tipo = "Basica",
    Personagem = "Eco",
    Shirt = 103945392168662,
    Pants = 3150559250,
    Face = 0,
    GraphicTShirt = 0,
    SkinColor = Color3.fromRGB(234, 184, 146),
    Accessories = { 129703155646269, 16200202276, 139364580058442, 118576934068135, 72774553724236 },
    -- Tipos: {129703155646269,"Hat"}, {16200202276,"Hair"}, {139364580058442,"Shoulder"}, {118576934068135,"Face"}, {72774553724236,"Front"}
    BodyParts = { Head = 82113642404818, Torso = 0, LeftArm = 0, RightArm = 0, LeftLeg = 0, RightLeg = 0 },
    Descricao = "Camiseta listrada preta e branca com suspensórios vermelhos e calça clássica de mímica.",
},

["Eco Noite de Neon"] = {
    Tipo = "Basica",
    Personagem = "Eco",
    Shirt = 192725675,
    Pants = 13381814549,
    Face = 0,
    GraphicTShirt = 0,
    SkinColor = Color3.fromRGB(234, 184, 146),
    Accessories = { 129703155646269, 16200202276, 139364580058442, 118576934068135 },
    -- Tipos: {129703155646269,"Hat"}, {16200202276,"Hair"}, {139364580058442,"Shoulder"}, {118576934068135,"Face"}
    BodyParts = { Head = 82113642404818, Torso = 0, LeftArm = 0, RightArm = 0, LeftLeg = 0, RightLeg = 0 },
    Descricao = "Corta-vento preto com faixas refletivas rosa neon e calça techwear combinando.",
},
```


---

## [INTEGRADO] Elo Skins

> ⚠️ Integrado sem a peça layered `11703084494` (Jacket) da `Elo Cristal`: roupa em camadas não aparece no R6 da partida, então ela ficaria só no lobby. Se quiser o sobretudo, troque por uma camisa clássica (Shirt) parecida.

> Pasta no Catalog Creator: `Skins de Elo` (4 skins concluídas; somadas à `Elo Contrabandista` já existente = 5/5 skins de loja completas).
> Observação: `Elo Cristal` contém 1 peça layered (`11703084494`, Jacket, Order 7) já montada pelo criador na pasta `Skins de Elo`.

```lua
["Elo Cristal"] = {
    Tipo = "Complexa",
    Personagem = "Elo",
    Shirt = 111079680579727,
    Pants = 9484312089,
    Face = 0,
    GraphicTShirt = 0,
    SkinColor = Color3.fromRGB(234, 184, 146),
    Accessories = { 17153070006, 99418297909963, 106231554723263, 116076697776627, 7333181422, 16537494530, 11703084494, 98306015041989, 111801622576345 },
    -- Tipos: {17153070006,"Hat"}, {99418297909963,"Hair"}, {106231554723263,"Front"}, {116076697776627,"Hat"}, {7333181422,"Hat"}, {16537494530,"Hat"}, {11703084494,"Jacket",true,7}, {98306015041989,"Shoulder"}, {111801622576345,"Face"}
    LayeredClothing = { { AssetId = 11703084494, Type = "Jacket", Order = 7 } },
    BodyParts = { Head = 115771546809448, Torso = 0, LeftArm = 0, RightArm = 0, LeftLeg = 0, RightLeg = 0 },
    Descricao = "Sobretudo escuro com cristais ciano no ombro e na cabeça, preservando o gorro e estilo do Elo.",
},

["Elo Receptor de Luxo"] = {
    Tipo = "Basica",
    Personagem = "Elo",
    Shirt = 16720791337,
    Pants = 9484312089,
    Face = 0,
    GraphicTShirt = 0,
    SkinColor = Color3.fromRGB(234, 184, 146),
    Accessories = { 99418297909963, 106231554723263, 16728066336, 124864207004738, 130220961007431, 118999287920689, 89319351936076, 98513101825165, 87074557587422 },
    -- Tipos: {99418297909963,"Hair"}, {106231554723263,"Front"}, {16728066336,"Hat"}, {124864207004738,"Neck"}, {130220961007431,"Front"}, {118999287920689,"Waist"}, {89319351936076,"Waist"}, {98513101825165,"Waist"}, {87074557587422,"Waist"}
    BodyParts = { Head = 115771546809448, Torso = 0, LeftArm = 0, RightArm = 0, LeftLeg = 0, RightLeg = 0 },
    Descricao = "Visual escuro de receptor clandestino com correntes e maleta de contrabando de luxo.",
},

["Elo Entregador"] = {
    Tipo = "Basica",
    Personagem = "Elo",
    Shirt = 84149466824763,
    Pants = 15101108908,
    Face = 0,
    GraphicTShirt = 0,
    SkinColor = Color3.fromRGB(234, 184, 146),
    Accessories = { 99418297909963, 106231554723263, 16728044187 },
    -- Tipos: {99418297909963,"Hair"}, {106231554723263,"Front"}, {16728044187,"Hat"}
    BodyParts = { Head = 115771546809448, Torso = 0, LeftArm = 0, RightArm = 0, LeftLeg = 0, RightLeg = 0 },
    Descricao = "Corta-vento vermelho e preto com calça cargo escura para entregas rápidas de rua.",
},

["Elo Camelô"] = {
    Tipo = "Basica",
    Personagem = "Elo",
    Shirt = 88630332166726,
    Pants = 110374811055386,
    Face = 0,
    GraphicTShirt = 0,
    SkinColor = Color3.fromRGB(234, 184, 146),
    Accessories = { 99418297909963, 106231554723263, 105073506736561, 120710938158276 },
    -- Tipos: {99418297909963,"Hair"}, {106231554723263,"Front"}, {105073506736561,"Front"}, {120710938158276,"Hat"}
    BodyParts = { Head = 115771546809448, Torso = 0, LeftArm = 0, RightArm = 0, LeftLeg = 0, RightLeg = 0 },
    Descricao = "Agasalho listrado vermelho e preto com calça escura e pochete atravessada.",
},
```


---

## [INTEGRADO] Fantasma Skins

> Pasta no Catalog Creator: `Fantasma Skins` (4 skins concluídas; somadas à `Fantasma Ilusionista` já existente = 5/5 skins de loja completas).
> Todos os itens novos conferidos (`IsForSale = true`), compatíveis com Rig R6 (sem layered clothing) e preservando integralmente a identidade base do Fantasma (`Head = 108646913163279`, fedora `15112930306`, cabelo preto `102114308142639` e óculos `79069681013023`).

```lua
["Fantasma Noite na Ópera"] = {
    Tipo = "Complexa",
    Personagem = "Fantasma",
    Shirt = 110463559804169,
    Pants = 4635035622,
    Face = 0,
    GraphicTShirt = 0,
    SkinColor = Color3.fromRGB(234, 184, 146),
    Accessories = { 15112930306, 102114308142639, 79069681013023, 122408811092633, 77412693261562, 123204120577419, 92499234578339 },
    -- Tipos: {15112930306,"Face"}, {102114308142639,"Hair"}, {79069681013023,"Face"}, {122408811092633,"Neck"}, {77412693261562,"Waist"}, {123204120577419,"Back"}, {92499234578339,"Front"}
    BodyParts = { Head = 108646913163279, Torso = 0, LeftArm = 0, RightArm = 0, LeftLeg = 0, RightLeg = 0 },
    Descricao = "Sobretudo gótico com colete brocado carmesim, luvas, capa longa de veludo vinho e rosa vermelha na lapela.",
},

["Fantasma Trench Bege"] = {
    Tipo = "Basica",
    Personagem = "Fantasma",
    Shirt = 9917435436,
    Pants = 9917017417,
    Face = 0,
    GraphicTShirt = 0,
    SkinColor = Color3.fromRGB(234, 184, 146),
    Accessories = { 15112930306, 102114308142639, 79069681013023 },
    -- Tipos: {15112930306,"Face"}, {102114308142639,"Hair"}, {79069681013023,"Face"}
    BodyParts = { Head = 108646913163279, Torso = 0, LeftArm = 0, RightArm = 0, LeftLeg = 0, RightLeg = 0 },
    Descricao = "Sobretudo bege clássico de detetive sobre colete escuro, gravata e calça preta.",
},

["Fantasma Noite Chuvosa"] = {
    Tipo = "Basica",
    Personagem = "Fantasma",
    Shirt = 85016613736911,
    Pants = 89811208077872,
    Face = 0,
    GraphicTShirt = 0,
    SkinColor = Color3.fromRGB(234, 184, 146),
    Accessories = { 15112930306, 102114308142639, 79069681013023, 10951282084 },
    -- Tipos: {15112930306,"Face"}, {102114308142639,"Hair"}, {79069681013023,"Face"}, {10951282084,"Back"}
    BodyParts = { Head = 108646913163279, Torso = 0, LeftArm = 0, RightArm = 0, LeftLeg = 0, RightLeg = 0 },
    Descricao = "Sobretudo preto de couro com brilho molhado de chuva e guarda-chuva preto fechado nas costas.",
},

["Fantasma Clube de Jazz"] = {
    Tipo = "Basica",
    Personagem = "Fantasma",
    Shirt = 93240173685620,
    Pants = 110201386269477,
    Face = 0,
    GraphicTShirt = 0,
    SkinColor = Color3.fromRGB(234, 184, 146),
    Accessories = { 15112930306, 102114308142639, 79069681013023 },
    -- Tipos: {15112930306,"Face"}, {102114308142639,"Hair"}, {79069681013023,"Face"}
    BodyParts = { Head = 108646913163279, Torso = 0, LeftArm = 0, RightArm = 0, LeftLeg = 0, RightLeg = 0 },
    Descricao = "Terno risca de giz preto com gravata vermelha e lenço combinando no bolso.",
},
```


---

## [INTEGRADO] Brecha Skins

> Pasta no Catalog Creator: `Brecha Skins` (4 skins concluídas; somadas à `Brecha Demolidor` já existente = 5/5 skins de loja completas).
> Todos os itens novos conferidos (`IsForSale = true`), compatíveis com Rig R6 (sem layered clothing) e preservando integralmente a identidade base do Brecha (`Head = 110134208515102`, gorro preto `83960657335506`, cabelo castanho `80472464811225` e cachecol vermelho `79576232848195`).

```lua
["Brecha Engenheiro de Túnel"] = {
    Tipo = "Complexa",
    Personagem = "Brecha",
    Shirt = 121849372448836,
    Pants = 15439035616,
    Face = 0,
    GraphicTShirt = 0,
    SkinColor = Color3.fromRGB(234, 184, 146),
    Accessories = { 83960657335506, 80472464811225, 79576232848195, 77767043506058, 84138941498487, 124580249684548, 14215961435 },
    -- Tipos: {83960657335506,"Hat"}, {80472464811225,"Hair"}, {79576232848195,"Neck"}, {77767043506058,"Waist"}, {84138941498487,"Front"}, {124580249684548,"Back"}, {14215961435,"Neck"}
    BodyParts = { Head = 110134208515102, Torso = 0, LeftArm = 0, RightArm = 0, LeftLeg = 0, RightLeg = 0 },
    Descricao = "Colete tático vermelho de demolição, óculos de soldador no pescoço, coldre de perna e mochila detonadora de dinamite nas costas.",
},

["Brecha Operário"] = {
    Tipo = "Basica",
    Personagem = "Brecha",
    Shirt = 10464496189,
    Pants = 10464512887,
    Face = 0,
    GraphicTShirt = 0,
    SkinColor = Color3.fromRGB(234, 184, 146),
    Accessories = { 83960657335506, 80472464811225, 79576232848195, 128855834539688 },
    -- Tipos: {83960657335506,"Hat"}, {80472464811225,"Hair"}, {79576232848195,"Neck"}, {128855834539688,"Waist"}
    BodyParts = { Head = 110134208515102, Torso = 0, LeftArm = 0, RightArm = 0, LeftLeg = 0, RightLeg = 0 },
    Descricao = "Macacão de obra laranja-avermelhado equipado com cinto de ferramentas na cintura.",
},

["Brecha Punk de Garagem"] = {
    Tipo = "Basica",
    Personagem = "Brecha",
    Shirt = 98089688160090,
    Pants = 100347540222539,
    Face = 0,
    GraphicTShirt = 0,
    SkinColor = Color3.fromRGB(234, 184, 146),
    Accessories = { 83960657335506, 80472464811225, 79576232848195 },
    -- Tipos: {83960657335506,"Hat"}, {80472464811225,"Hair"}, {79576232848195,"Neck"}
    BodyParts = { Head = 110134208515102, Torso = 0, LeftArm = 0, RightArm = 0, LeftLeg = 0, RightLeg = 0 },
    Descricao = "Jaqueta de couro preta cheia de tachas e spikes com calça punk preta e correntes.",
},

["Brecha Poeira"] = {
    Tipo = "Basica",
    Personagem = "Brecha",
    Shirt = 15781447471,
    Pants = 113562859777461,
    Face = 0,
    GraphicTShirt = 0,
    SkinColor = Color3.fromRGB(234, 184, 146),
    Accessories = { 83960657335506, 80472464811225, 79576232848195 },
    -- Tipos: {83960657335506,"Hat"}, {80472464811225,"Hair"}, {79576232848195,"Neck"}
    BodyParts = { Head = 110134208515102, Torso = 0, LeftArm = 0, RightArm = 0, LeftLeg = 0, RightLeg = 0 },
    Descricao = "Camiseta rasgada manchada de poeira de concreto com jeans escuro bem gasto.",
},
```


---

## [INTEGRADO] Pulso Skins

> Pasta no Catalog Creator: `Pulso Skins` (4 skins concluídas; somadas à `Pulso Paramédico` já existente = 5/5 skins de loja completas).
> Todos os itens novos conferidos (`IsForSale = true`; na `Pulso Guarda de Cofre` foi reutilizada exatamente a mesma camisa `123567831807256` + calça `132134555279363` de `Rasante Uniforme da CT` para manter o par canônico de lore), compatíveis com Rig R6 (sem layered clothing) e preservando integralmente a identidade base do Pulso (`Head = 71703642626449`, boné `73439249698852`, cabelo rosa `125274547108275` e tapa-olho `16492142863`).

```lua
["Pulso Comandante de Resgate"] = {
    Tipo = "Complexa",
    Personagem = "Pulso",
    Shirt = 13414062775,
    Pants = 13414061511,
    Face = 0,
    GraphicTShirt = 0,
    SkinColor = Color3.fromRGB(234, 184, 146),
    Accessories = { 73439249698852, 125274547108275, 16492142863, 18154390923, 138446832050015, 120303313101143, 95991867213987, 14254828554, 14254831170 },
    -- Tipos: {73439249698852,"Hat"}, {125274547108275,"Hair"}, {16492142863,"Face"}, {18154390923,"Waist"}, {138446832050015,"Back"}, {120303313101143,"Front"}, {95991867213987,"Neck"}, {14254828554,"Shoulder"}, {14254831170,"Shoulder"}
    BodyParts = { Head = 71703642626449, Torso = 0, LeftArm = 0, RightArm = 0, LeftLeg = 0, RightLeg = 0 },
    Descricao = "Armadura médica cibernética branca e azul-clara com peitoral tático, cruz neon no peito, ombreiras brancas e mochila de kit médico.",
},

["Pulso Guarda de Cofre"] = {
    Tipo = "Basica",
    Personagem = "Pulso",
    Shirt = 123567831807256,
    Pants = 132134555279363,
    Face = 0,
    GraphicTShirt = 0,
    SkinColor = Color3.fromRGB(234, 184, 146),
    Accessories = { 73439249698852, 125274547108275, 16492142863, 18154390923 },
    -- Tipos: {73439249698852,"Hat"}, {125274547108275,"Hair"}, {16492142863,"Face"}, {18154390923,"Waist"}
    BodyParts = { Head = 71703642626449, Torso = 0, LeftArm = 0, RightArm = 0, LeftLeg = 0, RightLeg = 0 },
    Descricao = "O uniforme antigo dos guardas de cofre do CT — par canônico de lore com Rasante Uniforme da CT.",
},

["Pulso Praia"] = {
    Tipo = "Basica",
    Personagem = "Pulso",
    Shirt = 13419483930,
    Pants = 127378527935254,
    Face = 0,
    GraphicTShirt = 0,
    SkinColor = Color3.fromRGB(234, 184, 146),
    Accessories = { 73439249698852, 125274547108275, 16492142863 },
    -- Tipos: {73439249698852,"Hat"}, {125274547108275,"Hair"}, {16492142863,"Face"}
    BodyParts = { Head = 71703642626449, Torso = 0, LeftArm = 0, RightArm = 0, LeftLeg = 0, RightLeg = 0 },
    Descricao = "Camisa havaiana azul-clara aberta com estampa de palmeiras e bermuda de praia azul-clara e branca.",
},

["Pulso Academia"] = {
    Tipo = "Basica",
    Personagem = "Pulso",
    Shirt = 7894388426,
    Pants = 16545736306,
    Face = 0,
    GraphicTShirt = 0,
    SkinColor = Color3.fromRGB(234, 184, 146),
    Accessories = { 73439249698852, 125274547108275, 16492142863 },
    -- Tipos: {73439249698852,"Hat"}, {125274547108275,"Hair"}, {16492142863,"Face"}
    BodyParts = { Head = 71703642626449, Torso = 0, LeftArm = 0, RightArm = 0, LeftLeg = 0, RightLeg = 0 },
    Descricao = "Regata branca simples e calça de moletom azul-clara para dia de treino.",
},
```


---

## [INTEGRADO] Sentinela Skins

> Pasta no Catalog Creator: `Sentinela Skins` (4 skins concluídas; somadas à `Sentinela Guarda Real` já existente = 5/5 skins de loja completas).
> Todos os itens novos conferidos (`IsForSale = true`), compatíveis com Rig R6 (sem layered clothing) e preservando integralmente a identidade base do Sentinela (`Head = 103333024244780`, gorro `93054414067930` e cabelo castanho `124829070704213`).

```lua
["Sentinela Instrutor Veterano"] = {
    Tipo = "Complexa",
    Personagem = "Sentinela",
    Shirt = 75829247805854,
    Pants = 10872670370,
    Face = 0,
    GraphicTShirt = 0,
    SkinColor = Color3.fromRGB(234, 184, 146),
    Accessories = { 93054414067930, 124829070704213, 125771978906864, 113500440507767, 18915453119, 18915463055, 105323662212413 },
    -- Tipos: {93054414067930,"Hat"}, {124829070704213,"Hair"}, {125771978906864,"Shoulder"}, {113500440507767,"Front"}, {18915453119,"Shoulder"}, {18915463055,"Shoulder"}, {105323662212413,"Waist"}
    BodyParts = { Head = 103333024244780, Torso = 0, LeftArm = 0, RightArm = 0, LeftLeg = 0, RightLeg = 0 },
    Descricao = "Sobretudo azul-marinho de oficial instrutor com medalhas douradas, ombreiras de oficial, cinto de couro e rádio no ombro.",
},

["Sentinela Patrulha Noturna"] = {
    Tipo = "Basica",
    Personagem = "Sentinela",
    Shirt = 8981196058,
    Pants = 4518473156,
    Face = 0,
    GraphicTShirt = 0,
    SkinColor = Color3.fromRGB(234, 184, 146),
    Accessories = { 93054414067930, 124829070704213, 125771978906864 },
    -- Tipos: {93054414067930,"Hat"}, {124829070704213,"Hair"}, {125771978906864,"Shoulder"}
    BodyParts = { Head = 103333024244780, Torso = 0, LeftArm = 0, RightArm = 0, LeftLeg = 0, RightLeg = 0 },
    Descricao = "Jaqueta de segurança com colete refletivo, distintivo, calça tática azul-marinho e rádio de patrulha.",
},

["Sentinela Treino de Tiro"] = {
    Tipo = "Basica",
    Personagem = "Sentinela",
    Shirt = 14134663589,
    Pants = 4518473156,
    Face = 0,
    GraphicTShirt = 0,
    SkinColor = Color3.fromRGB(234, 184, 146),
    Accessories = { 93054414067930, 124829070704213, 77767043506058, 124442197389942 },
    -- Tipos: {93054414067930,"Hat"}, {124829070704213,"Hair"}, {77767043506058,"Waist"}, {124442197389942,"Neck"}
    BodyParts = { Head = 103333024244780, Torso = 0, LeftArm = 0, RightArm = 0, LeftLeg = 0, RightLeg = 0 },
    Descricao = "Camisa azul com colete tático leve, protetor auricular no pescoço e coldre de perna para o estande.",
},

["Sentinela Folga"] = {
    Tipo = "Basica",
    Personagem = "Sentinela",
    Shirt = 80466345081522,
    Pants = 7527076277,
    Face = 0,
    GraphicTShirt = 0,
    SkinColor = Color3.fromRGB(234, 184, 146),
    Accessories = { 93054414067930, 124829070704213 },
    -- Tipos: {93054414067930,"Hat"}, {124829070704213,"Hair"}
    BodyParts = { Head = 103333024244780, Torso = 0, LeftArm = 0, RightArm = 0, LeftLeg = 0, RightLeg = 0 },
    Descricao = "Visual casual fora de serviço com camiseta branca lisa e jeans azul clássico.",
},
```

---

## [INTEGRADO] Véu, Cadeado e Caçador Skins (lote 2, colado no chat)

Integradas direto no `SkinsConfig` em 03/12/2026 (12 skins). Todos os acessórios foram conferidos no catálogo: os tipos batem e estão à venda.

| Personagem | Complexa (Gemas) | Tática 2.500 CR | Rara 1.800 CR | Básica 1.200 CR |
|---|---|---|---|---|
| Véu | Maestra do Silêncio (Lendária, 250 ◆) | Biblioteca | Inverno | Corredora |
| Cadeado | Cofre-Forte (Épica, 180 ◆) | Noite | Serralheira | Escola de Arte |
| Caçador | Inspetor-Chefe (Épica, 180 ◆) | Arquivo | Capa de Chuva | Folga |

Ids: `veu_maestra_do_silencio`, `veu_biblioteca`, `veu_inverno`, `veu_corredora`, `cadeado_cofre_forte`, `cadeado_noite`, `cadeado_serralheira`, `cadeado_escola_de_arte`, `cacador_inspetor_chefe`, `cacador_arquivo`, `cacador_capa_de_chuva`, `cacador_folga`.
