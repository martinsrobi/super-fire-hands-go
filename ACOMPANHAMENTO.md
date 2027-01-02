# SUPER FIRE HANDS GO — Acompanhamento e Backlog

> Jogo de luta 2D feito a partir dos desenhos do sobrinho.
> **Versão atual:** Fase 21 (`v21.0`) · 18/12/2026 · **Jogar:** https://martinsrobi.github.io/super-fire-hands-go/ · arquivo `Super_Fire_Hands_Go_Phase21.html` (17 MB; offline, exceto o modo online)
> **Repositório:** https://github.com/martinsrobi/super-fire-hands-go

---

## 1. Histórico de versões

| Fase | O que mudou | Quem fez |
|---|---|---|
| 16 | Base: 10 lutadores, 4 cenários, CPU, combo de 3, especial, treino, toque no celular | Robson |
| 17 | **BLINDMEN** com a arte definitiva (pose `charge`, `fireHands`, `palmBurst`), botão **SORTEAR** na seleção | Robson |
| 18 | Impacto, contagem, relógio, HUD do desenho, tela WINER, 2 jogadores, controle de videogame, IA com 3 níveis, sons novos, nomes do desenho, galeria extra, arquivo 3× menor e offline | Claude (base: Fase 17 do Robson) |
| 54 | **Online sem travar**: pacotes ~70% menores (o placar e a sombra são desenhados em cada celular, enfeites do cenário mandados mais devagar), fila controlada para não acumular atraso, movimento suave no celular de quem entra, resolução Full HD (iPhone um pouco menor no online), 14 s de tolerância antes de derrubar alguém. **Torneio novo**: 3–5 pessoas todos contra todos + final; 6–8 dois grupos + semifinal + final; 9–16 chaves. Botão ✖ SAIR na tela das chaves. Seta ▼ VOCÊ só quando os dois escolhem o mesmo lutador | Claude |
| 53 | **Saber quem é quem**: rosto do lutador ao lado da barra de vida, com o nome dele; ▼ VOCÊ em cima do seu boneco (cada celular vê o seu) e CPU no modo contra o computador | Claude |
| 52 | **Conexão**: retransmissão quando o Wi-Fi não deixa os celulares se falarem, reconexão automática, botão 🔍 TESTAR CONEXÃO com o motivo da falha; **torneio em passos** com convite pelo WhatsApp; pergunta antes de SAIR | Claude |
| 51 | Tela de vitória com **WINNER!** escrito certo em inglês | Claude |
| 50 | **Online mais simples, em passos**: primeiro CRIAR SALA ou ENTRAR NA SALA DO AMIGO; quem cria vê só o código grande, CONVIDAR PELO WHATSAPP e CANCELAR; quem entra vê só o campo do código. **Convite por link**: o amigo toca no link do WhatsApp, toca em JOGAR e entra direto na sala | Claude |
| 49 | **Fluidez.** Online: sem risco preto nem recife fora do lugar na tela do convidado; o anfitrião envia 50 quadros por segundo em vez de 30; cada celular mostra os textos da luta no próprio idioma. Pulo: não se perde mais depois de golpe ou chute e sai na hora ao aterrissar. Carregamento: as imagens ficam guardadas entre lutas e são preparadas no menu, e o CARREGANDO só aparece se demorar. **O convidado vê o próprio lutador andar e pular na hora**, sem esperar a resposta do anfitrião | Claude |
| 48 | Em cima da Fase 47 do Robson (X.MAX e SORTEAR no alto). O botão de idioma mostra **🇧🇷 PT-BR** e fica na mesma linha também em húngaro. **Online em janela**: ao tocar em ONLINE, abre uma janela no meio da tela para criar a sala ou digitar o código, sem precisar rolar | Robson + Claude |
| 47 | Novo lutador X.MAX, SORTEAR no alto entre os dois quadros e mais um desenho na galeria | Robson |
| 44 | **Opção em húngaro** (botão 🇭🇺 MAGYAR na abertura e no menu, e o jogo lembra a escolha). **Pulo mais alto** para passar por cima do PODER. **Treino removido.** O quadro do jogador fica azul e o do adversário vermelho, iguais às cartas. Kooco agora se chama **KOOCD** | Claude |
| 43 | Em cima da Fase 42 do Robson (botões novos, controle de arrastar e DEFESA). **Fundo inteiro no iPhone** de novo. **Sem 2 jogadores no mesmo celular.** **Online:** o anfitrião só começa depois que o convidado escolhe o lutador e toca em SEGUIR, e isso vale de novo a cada volta ao menu ou troca de lutador. **PODER com barra azul própria**: enche em uns 3,5 s e o botão fica apagado enquanto carrega, valendo também para a CPU e no online | Robson + Claude |
| 42 | Botões novos: arrastar para mover, pular e agachar, e botão de DEFESA | Robson |
| 41 | Faixa de cima (barras de vida) **meio transparente** de novo: mostra o cenário atrás e some suave embaixo, sem linha; "ESPECIAL" com contorno para ler em cenário claro | Claude |
| 40 | **Abre no iPad/iPhone como app da tela inicial**: o site agora carrega as imagens e sons em arquivos separados (página de 1,4 MB em vez de 31 MB), com tela de "CARREGANDO…" e modo sem internet guardando arquivo por arquivo. No iPad/iPhone a tela vai até 1080 linhas e o fundo até 2048 px, para caber na memória | Claude |
| 39 | Polvo passa **atrás** do templo e das colunas da direita no fundo do mar (recorte do recife refeito para o fundo novo) | Claude |
| 38 | **Fundo do mar vivo** (Robson): polvo novo animado (96 quadros), águas-vivas e cardumes, recife na frente dos lutadores, sombra azul no chão e novo fundo do mar. Testado por Claude: tudo passou, inclusive no online | Robson + Claude |
| 35 | Lutadores e o **"já" sincronizados**; **fundo do mar com som de água sem perder volume** | Claude |
| 34 | **Música nova no menu** ("Menu", 30 s, feita para repetir) | Claude |
| 33 | Revisão da Fase 32 do Robson: **resolução acompanha a tela** (até 1440), **online voltou a funcionar** (mensagens grandes divididas), cenário seguro em celular com limite de textura 2048, cipós em WebP | Claude |
| 32 | (Robson) Cenários em alta resolução (QHD) com cenário vivo (morcegos e vultos na caverna, vapor e brasas na cozinha, jacaré na selva, polvo nadando no mar), Beast Master com **CHICOTE DE CIPÓ** e balanço no cipó, novo acerto no ar, placar reposicionado | Robson |
| 27 | **🏆 TORNEIO online até 16 celulares** (chaves de copa, quem sobra passa direto, todos assistem ao vivo, W.O., campeão) e botão **◀ VOLTAR** do menu para a abertura | Claude |
| 26 | CPU mais forte nos 3 níveis (Difícil bem mais), "hihi, perdeu!" em todo round perdido, sem o "nihahaha", ícone novo do app | Claude |
| 25 | Online: sala travada depois de conectar, botão SAIR DA SALA, código visível acima do teclado; **vozes no especial do MONSTER ("Água!") e do DR. KABUM (risada), "hihi, perdeu!" para quem perde a partida e risada para quem apanha muito** | Claude |
| 24 | **Primeira voz gravada**: contagem 1, 2, 3, JÁ! | Claude |
| 23 | **Modo HISTÓRIA** (5 lutas + chefão), **música própria em cada cenário**, **efeito único no especial de cada lutador** | Claude |
| 22 | **Instala como app** (ícone com o logo do sobrinho, abre em tela cheia sem aviso, funciona sem internet); horizonte dos cenários mais baixo | Claude |
| 21 | **Cenários novos** gerados pelo Robson, um arquivo por cenário; contagem que não libera a luta antes da hora | Robson (arte) + Claude |
| 20 | **Modo ONLINE**: cada um no seu celular, com código de sala; jogo publicado no GitHub Pages | Claude |
| 19 | Tela sem esticar no celular, resolução dobrada, cenários ampliados por IA (EDSR), lutadores maiores na cozinha, selva e fundo do mar, sombra no chão, teclas que não se perdem em quadros lentos | Claude |

---

## 2. Como o jogo está hoje

**Lutadores (11):** BLINDMEN, Ninja, Nightmare Maker, Beast Master, Roboss, Dr. Kabum, Cosmic Slime, Gladiator, Kooco, Monster, Rock + Sortear.

**Cenários (4):** Nightmare House, The Jungle, The Kitchen, Under Sea.

**Modos:** 1 jogador × CPU (Fácil / Normal / Difícil) · 2 jogadores no mesmo teclado ou com 2 controles · **🌐 Online (cada um no seu celular)** · Treino.

**Regras:** melhor de 3 rounds · 200 de vida · round de 60 s (se o tempo acabar, vence quem tiver mais vida; empate repete o round).

### Controles

| Ação | 1 jogador | J1 (modo 2 jogadores) | J2 (modo 2 jogadores) | Controle de videogame |
|---|---|---|---|---|
| Andar | ← → | A D | ← → | Direcional / analógico |
| Pular | X ou ↑ | W | ↑ | A (botão de baixo) |
| Defender | ↓ | S | ↓ | Direcional para baixo |
| Golpe | Z | F | K ou Num 1 | X |
| Chute | A | G | L ou Num 2 | Y |
| Poder | C | H | Ç ou Num 3 | B |
| Especial (barra cheia) | V | T | O ou Num 0 | RB / RT |
| **Rasteira** (passa pela defesa) | ↓ + Chute | S + G | ↓ + L | Baixo + Y |
| Pausa | P | P | P | — |

No celular, os botões de toque controlam o Jogador 1.

---

## 3. Backlog

### ✅ Resolvido

| # | Item | Fase | Como ficou |
|---|---|---|---|
| 1 | BLINDMEN jogável | 17 | Arte definitiva com cabelo de fogo, viseira e "Fire Hands" |
| 2 | Escolher lutador por sorteio | 17 | Card "?" na seleção |
| 3 | 5 s em que a CPU ficava parada e apanhava de graça | 18 | Contagem **ROUND · 3 · 2 · 1 · LUTE!** trava os dois lados |
| 4 | Ficar parado reduzia o dano a 45% | 18 | Removido |
| 5 | Especial fraco (24) | 18 | Agora tira **45** (≈ 22% da vida) |
| 6 | Golpe sem sensação de impacto | 18 | Pausa curta no acerto (hit-stop), tremor de câmera e vibração no celular |
| 7 | Defender o tempo todo era seguro | 18 | **Rasteira** (↓ + Chute) passa pela defesa; a CPU também usa |
| 8 | Sprites desenhados e nunca usados | 18 | `hit` vira o 2º soco do combo, `crouch` aparece ao aterrissar e na rasteira, `low` é a rasteira |
| 9 | Sem tempo de round | 18 | Relógio de 60 s (fica vermelho nos últimos 10 s) |
| 10 | Barra de vida diferente do desenho | 18 | Barra cinza com vida vermelha e ponta laranja e amarela (como no papel), rastro branco do dano e pisca com vida baixa |
| 11 | Logo VS do desenho | 18 | V azul e S vermelho entre as barras |
| 12 | Placar só em texto | 18 | Bolinhas de round ganho embaixo de cada barra |
| 13 | Tela de vitória | 18 | Tela **WINER!** com o vencedor, o placar e os botões **REVANCHE** e **PERSONAGENS** |
| 14 | Tecla R recarregava a página no meio da luta | 18 | Removida; a revanche é pela tela final |
| 15 | Só dava para jogar contra a CPU | 18 | **Modo 2 jogadores** no mesmo teclado |
| 16 | Sem suporte a controle | 18 | Controles de videogame (1 ou 2) |
| 17 | CPU previsível e sem defesa | 18 | 3 níveis: defende reagindo, usa rasteira contra quem defende, solta poder de longe (Normal e Difícil) |
| 18 | Faltavam sons | 18 | Bipes da contagem, som de "LUTE!", aviso de barra de especial cheia, som de aterrissagem |
| 19 | Música sempre igual | 18 | Acelera quando alguém está com menos de 25% de vida |
| 20 | Fundo do mar sem som abafado | 18 | Filtro "debaixo d'água" em todos os sons do Under Sea |
| 21 | Nomes diferentes dos do desenho | 18 | Beast Master, Gladiator, Monster; cenários com os nomes que ele escreveu |
| 22 | Galeria dos desenhos | 18 | Seção **EXTRA** com 13 desenhos (ver seção 5) |
| 23 | Precisava de internet para abrir | 18 | Motor do jogo (Phaser 3.80.1) embutido no arquivo |
| 24 | Arquivo de 47 MB (lento no celular) | 18 | Imagens convertidas para WebP: **15 MB** no total, já com a galeria |
| 25 | Botão de som tampava o VS durante a luta | 18 | Botão foi para baixo, junto do Pausa |
| 26 | Imagem esticada no celular (a tela 960×540 era puxada para o formato do aparelho, uns 20% mais larga no seu) | 19 | A largura do jogo segue o formato da tela (de 960 a 1280); nada mais distorce |
| 27 | Desenho borrado no celular | 19 | Em telas de alta densidade o jogo é desenhado em resolução dobrada (1920×1080 ou mais); textos e barras também |
| 28 | Cenários em baixa resolução | 19 | Os 4 cenários foram ampliados 2× por super-resolução com IA (EDSR): de 1086×362 para 2172×724 cada |
| 29 | Cenário esticado de forma desigual (mais largo que alto) | 19 | Escala igual nos dois sentidos, centralizado |
| 30 | Cozinha grande demais em relação aos lutadores | 19 | Lutadores maiores por cenário: cozinha ×1,24 · selva ×1,12 · fundo do mar ×1,12 · Nightmare House ×1 (`DATA.stageScale`) |
| 31 | Sem sombra no chão | 19 | Sombra suave embaixo de cada lutador; diminui e clareia no pulo e é mais fraca debaixo d'água |
| 32 | Toque rápido na tecla às vezes não contava (quando o jogo ficava lento) | 19 | As teclas são registradas no momento do aperto, não no próximo quadro |
| 41 | Multiplayer só no mesmo aparelho | 20 | **Modo ONLINE**: CRIAR SALA gera um código de 4 letras; o outro digita e ENTRA. Cada um escolhe o lutador; o anfitrião escolhe a fase e começa |
| 42 | Jogo só como arquivo no celular | 20 | Publicado em https://martinsrobi.github.io/super-fire-hands-go/ (repositório público, com a galeria) |
| 43 | Pausa, vitória, revanche e saída no online | 20 | Pausa em qualquer celular pausa os dois; telas de vitória e derrota em cada lado; revanche pelo anfitrião; quem sai volta ao menu e o outro é avisado |
| 45 | Cenários antigos ampliados por IA, com pouco detalhe | 21 | **4 cenários novos** em 2172×724: Kitchen (salão), Jungle (lago e cachoeira), Under Sea (ruínas e raias), Nightmare House (caverna de cristais). Chão amplo e centro livre |
| 46 | Os 4 cenários numa imagem só (passaria do limite de textura do celular com imagens grandes) | 21 | Cada cenário é uma imagem separada e só o da luta é carregado |
| 47 | A CPU podia atacar com a contagem ainda no "3" quando o celular demorava a carregar | 21 | A luta só é liberada no instante do "LUTE!"; o relógio mostra 60 durante a contagem |
| 44 | Queda de conexão | 20 | Sinal de "estou aqui" a cada 2 s; sem sinal por 7 s, os dois voltam ao menu com aviso |
| 49 | Aviso do Chrome "Para sair da tela cheia..." cobria os botões no início da luta | 22 | **Instalar como app**: aberto pelo ícone, já abre em tela cheia e deitado, sem o aviso. No navegador, a tela cheia é pedida no JOGAR da abertura, então o aviso aparece antes do menu e some antes da luta |
| 50 | Jogo dependia de internet a cada abertura pelo link | 22 | O app guarda o jogo no celular: depois da 1ª vez, abre mesmo sem internet (o online continua precisando de internet para conectar) |
| 51 | Sem ícone próprio | 22 | Ícone feito com o **logo desenhado pelo sobrinho** (SUPER em cima, FIRE HANDS GO embaixo, no papel do desenho) |
| 52 | Horizonte no meio da tela, muito chão vazio | 22 | Cada cenário é encaixado pela própria linha do horizonte, logo acima dos pés dos lutadores; aparece mais cenário (cachoeiras, arcos, ruínas) e menos chão |
| 53 | CPU fácil demais no Normal e no Difícil | 22 | **Fácil** igual; **Normal** = o antigo Difícil; **Difícil** novo: pensa 2× mais rápido, defende 55% dos golpes, quebra a defesa com rasteira, usa o especial quase sempre, pune quem erra golpe de perto e bate 30% mais forte. Medido com o jogador parado por 12 s: perde 20 de vida no Fácil, 26 no Normal e 53 no Difícil (de 200) |
| 54 | Uma música só para todas as lutas | 23 | **4 trilhas novas**, compostas e sintetizadas para o jogo (loop sem emenda, ~30 s cada): Nightmare House (ré menor, coral, sinos, bateria pesada), Jungle (tambores, congas, marimba, flauta), Kitchen (banquete animado: tuba, pizzicato, glockenspiel), Under Sea (piano elétrico, bolhas, acordes de sonho). A antiga foi retirada |
| 55 | No fundo do mar o filtro "abafado" abafava também a música | 23 | Só os efeitos ficam abafados; a música passa limpa |
| 56 | Especiais diferentes só no visual | 23 | **Cada especial tem um efeito próprio** (só se acertar sem defesa), com o nome na tela e som próprio. Tabela na seção 6c |
| 57 | Sem modo para jogar sozinho com começo, meio e fim | 23 | **📖 HISTÓRIA**: escolhe o lutador; 5 adversários sorteados (sem repetir) e o **chefão NIGHTMARE MAKER** na Nightmare House (ROCK, se você jogar com o Nightmare). Fácil nas lutas 1–2, Normal nas 3–5, Difícil no chefão. Tela de escada antes de cada luta (vencidos em cinza ✓). Perdeu: tenta a mesma luta. Zerou: tela **CAMPEÃO!** e ⭐ na carta do lutador (fica salva no aparelho) |
| 58 | Botão da galeria também no menu dos lutadores, apertando a tela | 23 | A galeria fica **só na abertura** (tela do logo) e abre **em tela cheia**; ao fechar, volta para a abertura. O menu ficou mais limpo |
| 59 | Contagem com bipes | 24 | **Voz gravada** (teste com o filho do Robson): a contagem do início de cada round passou a ser **1, 2, 3, JÁ!** na tela e na voz, no ritmo em que ele gravou (antes era 3, 2, 1, LUTE!). Toca também no online. A gravação (3 s, m4a) foi cortada em 4 partes, limpa (graves, ruído), comprimida, com o volume igualado e um eco leve de locutor. Sem gravação, volta o bipe |
| 60 | Online: raramente, erro no celular do convidado ao sair da luta (chegava um quadro depois da tela fechar) | 24 | O convidado ignora quadros que chegam depois que a tela da luta fecha; online 32/32 em 3 rodadas seguidas |
| 61 | Online: tocar em CRIAR SALA ou ENTRAR depois de conectado derrubava a conexão | 25 | Depois de conectar, CRIAR SALA, ENTRAR e o campo do código ficam **cinzas e travados** nos dois celulares. Para sair de propósito, aparece o botão **SAIR DA SALA**, que avisa o outro jogador e libera os botões de novo |
| 62 | Online: o teclado cobria o campo do código | 25 | Ao tocar no CÓDIGO, a caixa da sala **sobe para o alto da tela** com letras maiores (o botão SOM some enquanto digita). Com 4 letras o teclado fecha sozinho, mostrando o código inteiro; aí é só tocar em ENTRAR |
| 63 | Especiais sem voz | 25 | **MONSTER** grita **"Água!"** (voz do sobrinho) e **DR. KABUM** solta uma **risada** (voz da sobrinha) ao começar o especial, por cima do som do poder. Também tocam no online |
| 64 | Derrota sem graça | 25 | Quem **perde a partida** (a 2ª rodada perdida) ouve **"hihi, perdeu!"**, sorteando entre 2 gravações para variar. Contra a CPU toca só quando você perde; em 2 jogadores e online toca sempre (alguém perdeu) |
| 65 | Ninguém zoava quem estava apanhando | 25 → **removido na 26** (ficou estranho no meio da luta; outra risada depois) | **Risada "nihahaha"** quando um lutador apanha muito: 3 golpes seguidos em até 3 s sem revidar, ou 50+ de vida em 3 s (um especial sozinho não basta). Vale para qualquer lutador e lado; espera 9 s para repetir; não toca no Treino |
| 66 | "Hihi, perdeu!" só no fim da partida | 26 | Toca **em todo round perdido**: contra a CPU, sempre que você perde um round; em 2 jogadores e online, quem perde ouve. Se sair o áudio longo no meio da partida, o próximo round espera ele terminar |
| 67 | Dificuldade ainda fácil ("ganho praticamente todas") | 26 | Medido com um robô agressivo (soco, chute, rasteira, poder e especial), em 15 s de luta; número = vida da CPU menos a do robô, em média: **Fácil −172 → −149**, **Normal −170 → −57**, **Difícil +6 → +56** (CPU vence 5 de 7). O que mudou: pensa mais rápido nos 3 níveis; **defende quando você começa um golpe** e **contra-ataca na recuperação** do seu golpe; pula o poder quando está longe e foge da rasteira; usa mais o especial e a rasteira contra quem defende; no Difícil bate ×1,6 e recebe 85% do dano. A medição mostrou que contra-atacar no meio da sua sequência deixava a CPU mais fraca, então isso foi tirado |
| 68 | Ícone do app | 26 | Novo ícone: o desenho "SUPER FIRE HANDS GO" que o Robson mandou (192, 512 e versão adaptável do Android) |
| 69 | Sem botão para voltar do menu dos lutadores para a abertura (onde ficam os desenhos) | 27 | **◀ VOLTAR** no canto de cima do menu leva para a tela de abertura, com o logo e a galeria |
| 70 | Jogar em grupo | 27 | **🏆 TORNEIO**, cada um no seu celular, até 16 pessoas. Tudo foi testado com 4 celulares simulados (23 checagens). Funciona assim: (1) **Inscrição:** todos digitam o nome (fica guardado no aparelho); um toca em CRIAR TORNEIO e recebe um código de 4 letras; os outros entram com o código. Todos veem a lista de inscritos e escolhem o lutador nas cartas. (2) **Chaves sorteadas** como numa copa (2 a 16 pessoas): se o número não fecha, quem fica sem par **passa direto**, e nunca há chave vazia contra vazia. As fases se chamam OITAVAS, QUARTAS, SEMIFINAL e FINAL. Opção de lutas de 1 round, para o torneio ser mais rápido. (3) **Lutas:** o organizador toca em ▶ COMEÇAR PRÓXIMA LUTA. O cenário é sorteado e o placar mostra os nomes. Só os dois da luta têm controle; os outros veem a luta ao vivo com o selo 👀 ASSISTINDO (o organizador também, se não for a vez dele). (4) **Entre as lutas:** todos voltam para as chaves e podem trocar o lutador pela fileira "SEU LUTADOR". (5) **Quem sai** do torneio perde por **W.O.** e o adversário avança. (6) **Fim:** tela 🏆 CAMPEÃO DO TORNEIO para todos e botão NOVO TORNEIO, com a mesma turma. O celular do organizador roda as lutas, então ele deve ficar com o jogo aberto e na mesma rede |
| 71 | COSMIC SLIME sem voz no especial | 27 | O especial do **COSMIC SLIME** toca **"Ai, que nojo!"**, gravado por eles, no começo do golpe e também no online |
| 72 | Vozes do especial curtas | 27 | MONSTER agora grita **"Água! Água!"** e DR. KABUM ri **duas vezes** ("hahaha, hahaha"): a mesma gravação repetida com uma pausa curta, a segunda um pouco mais baixa |
| 73 | Especial curto para a fala dupla | 27 | O especial do **MONSTER** e do **DR. KABUM** ficou **45% mais longo** (cerca de 2,8 s: carga, disparo e impacto mais lentos). A risada dupla ficou mais colada e 8% mais rápida. O **"Água! Água!"** agora é a **gravação nova**, com ele falando duas vezes |
| 74 | Música do menu | 27 | **Música nova no menu de escolha** ("Intro1", enviada pelo Robson). A introdução (0 a 2,6 s) toca uma vez; depois o trecho de 2,62 a 15,28 s repete sem parar. A emenda foi escolhida onde as batidas se encaixam e tem meio segundo de mistura, sem pulo. O volume ficou igual ao da música antiga |
| 75 | Fase 32: **online e torneio caíam ao começar a luta** ("O outro jogador saiu da sala") | 33 | Com o cenário vivo e o cipó, o primeiro quadro da luta passou de 16 KB, o limite do canal JSON do PeerJS, e a conexão era derrubada (erro *message-too-big*). Agora qualquer mensagem grande é dividida em pedaços de 7 KB e remontada do outro lado. Online 32/32 e torneio 23/23 |
| 76 | Fase 32: jogo mais pesado (resolução fixa de 1440 px em qualquer celular) | 33 | A resolução agora **acompanha a tela do aparelho**, com teto de 1440. No celular do Robson (1200 px de altura) desenha 1200, sem perder nitidez e com 30% menos pontos que antes; celulares menores ficam bem mais leves. Medido no computador de testes (sem placa de vídeo): **5,2 → 9,2 quadros por segundo**, e a luta começa mais rápido |
| 77 | Cenários de 2560 px podiam ficar pretos em celulares com limite de textura 2048 | 33 | Se o aparelho não aceita o tamanho, o jogo reduz o cenário sozinho antes de montar. Testado simulando o limite de 2048 |
| 78 | Quadros do cipó em PNG | 33 | Convertidos para WebP com transparência: 525 KB → 149 KB |
| 79 | Música do menu ainda era a gravação de teste | 34 | Entrou a música **"Menu"** enviada pelo Robson. Ela foi feita para repetir (32 batidas em 30 s, emenda limpa do fim no começo), então o loop é a **faixa inteira**, de 0 a 30 s, sem cortes nem mistura. Estéreo, 160 kbps, volume igualado ao das outras músicas (−13 LUFS) |
| 80 | Parecia que os lutadores começavam no "3", e não no "já" | 35 | Eles já ficavam parados até o JÁ! (medido: ninguém se mexe antes, mesmo segurando andar), mas a gravação tem um "jjjjá" comprido: 0,4 s de "jjj" antes do "á". O "JÁ!" aparecia e eles andavam enquanto a voz ainda estava no "jjj". Agora o "jjj" ficou mais curto (~0,2 s) e a voz começa 0,36 s antes do JÁ!, de modo que o **"á" cai junto com o JÁ! e com o primeiro passo** (medido: 27 ms de diferença). Também no online |
| 81 | No fundo do mar o som ficava abafado e baixo (3,6 dB abaixo dos outros cenários) | 35 | Antes era um filtro que cortava tudo acima de 1150 Hz. Agora a sensação de água vem de: agudos só um pouco mais baixos (−6 dB acima de 2,8 kHz, golpes e vozes continuam claros), graves reforçados (+3 dB, "pressão" da água), uma **ondulação líquida** leve, um **eco curto de tanque** e **bolhinhas** nos golpes, quedas e defesas. O volume fica empatado com os outros cenários (0,1 dB de diferença). A música não passa pelo efeito. O eco e a ondulação só ficam ligados na luta no fundo do mar |
| 82 | Conferir o fundo do mar novo (Fase 38) no celular e no online | 38 | Polvo nada e troca de quadro, 6 criaturas animadas, recife na frente e sombra azul nos dois lutadores. No online, o celular convidado mostra tudo, sem textura faltando e sem cair a conexão. Fluidez igual à Fase 35 no fundo do mar (8,7 FPS no teste sem placa de vídeo); a luta abre 0,3 s mais devagar por causa do recife. As folhas de animação têm até 1920 px, dentro do limite dos celulares |
| 83 | O polvo passava na frente do templo e das colunas da direita | 39 | O recorte que deixa as ruínas na frente era do fundo do mar antigo; do lado direito ele não batia mais com o templo novo. Foi redesenhado em cima do fundo novo: templo, colunas, arco pequeno e corais da direita ficam na frente do polvo, e ele continua aparecendo pelos vãos entre as colunas. O lado esquerdo já estava certo. Não precisou refazer desenhos |
| 84 | No iPad Air 3, pelo ícone da tela inicial, aparecia "Um problema ocorreu repetidamente" | 40 | No iPad/iPhone todo navegador usa o motor do Safari, e o app da tela inicial tem pouca memória. O jogo era um arquivo único de 31 MB com todas as imagens e sons dentro, e o modo sem internet ainda guardava esse arquivo inteiro duas vezes. Agora o site publica a página leve (1,4 MB) e 291 arquivos de imagem e som em `assets/`; o iPad só carrega o que a tela usa. Memória na abertura: de 65 MB para 6 MB. No iPad/iPhone a tela vai até 1080 linhas e o fundo até 2048 px. O jogo continua sendo editado como arquivo único: na publicação, o `split_build.py` separa os arquivos sozinho |
| 85 | No iPhone, o fundo aparecia picado em pedaços | 43 | Vinha de uma mudança minha da Fase 40: no iPhone/iPad eu reduzia o fundo redesenhando a imagem num canvas, e o iOS desenha imagens grandes encolhidas num canto. A redução saiu, e o fundo volta a ir direto para a placa de vídeo. O recife da frente do fundo do mar, que também era redesenhado a partir do fundo, agora vem pronto como imagem |
| 86 | Tirar 2 jogadores no mesmo celular | 43 | Saiu do menu. O online e o torneio continuam |
| 87 | Online: esperar o convidado escolher o lutador | 43 | Até o convidado tocar em SEGUIR, o botão do anfitrião fica cinza com "ESPERANDO O CONVIDADO ESCOLHER…". Se o convidado trocar de lutador ou os dois voltarem ao menu, ele precisa tocar em SEGUIR de novo |
| 88 | O PODER saía sem parar | 43 | O PODER ganhou uma barra azul fina embaixo da barra do ESPECIAL. Ela esvazia a cada poder e enche sozinha em uns 3,5 s; o tempo pode ser trocado em `DATA.powerCharge`. Enquanto carrega, o botão fica apagado e vai enchendo de azul. Vale para o jogador, a CPU e o convidado no online. O ESPECIAL continua com a barra dele |
| 89 | Tirar o Treino (especial sempre cheio) | 44 | A opção saiu do menu |
| 90 | Cor do jogador 1 igual à do personagem escolhido | 44 | O quadro do JOGADOR fica azul, como a carta escolhida, e o do ADVERSÁRIO fica vermelho. O quadro da vez fica aceso e o outro mais apagado |
| 91 | Opção em húngaro para o sobrinho jogar com os amigos | 44 | Botão 🇭🇺 MAGYAR / 🇧🇷 PORTUGUÊS na abertura e no menu, e o jogo lembra a escolha. Traduz menu, online, torneio, história, galeria, botões da luta e textos da luta: MENET 1, RAJTA!, GYŐZELEM e os nomes dos golpes. As vozes gravadas continuam em português. Nomes dos lutadores e dos cenários não mudam. Os textos ficam em `hu.py` / `I18N`: para corrigir uma palavra, é só trocar ali |
| 92 | Ninja não conseguia pular por cima do poder | 44 | Medido: todos pulavam a mesma altura (192 px), e os poderes do Nightmare e do Kooco passam a uns 150 px do chão. Pulando para frente, contra o Nightmare, só dava para desviar pulando no mesmo instante. O pulo agora vai a 228 px para todos (`DATA.jumpHeight`), e a câmera sobe um pouco mais no alto do pulo. Pulando para frente, a janela para desviar dos poderes altos (Nightmare, KOOCD, Blindmen) ficou uns 4 vezes maior; o lutador ainda precisa pular logo que o outro solta o poder |
| 93 | Nome do Kooco | 44 | Agora aparece como KOOCD. Na galeria, o desenho continua com a legenda "COOKD × MONSTER", como está no desenho |
| 94 | O botão PORTUGUÊS caía para a linha de baixo | 48 | Agora mostra 🇧🇷 PT-BR, e em húngaro a linha de opções fica um pouco mais compacta para caber tudo junto. Não precisou abreviar as palavras em húngaro |
| 95 | Online: criar a sala ou digitar o código sem rolar a tela | 48 | Tocar em ONLINE abre uma janela no meio da tela com CRIAR SALA, o código e ENTRAR. Ela sobe quando o teclado aparece e fecha sozinha quando os dois se conectam. Tocar em ONLINE de novo reabre a janela, com o SAIR DA SALA. O ✕ ou um toque fora fecham. Se a conexão cai, a janela volta. Sem sala, o botão de baixo mostra "🌐 CRIAR OU ENTRAR NUMA SALA" e também abre a janela |
| 96 | Online: risco preto no meio do cenário | 49 | O anfitrião mandava a posição e o tamanho das duas metades do fundo arredondados, e no convidado elas não se encostavam mais. Agora essas duas imagens vão com precisão total |
| 97 | Online: pedaço do fundo do mar fora do lugar | 49 | O convidado montava uma cópia própria do recife da frente, que ficava parada no canto, além da cópia que vem do anfitrião. A cópia própria foi tirada |
| 98 | Pulo na diagonal não saía ou demorava | 49 | Medido em todos os lutadores: depois de golpe ou chute, o pulo era sempre perdido, porque o pedido valia só 0,155 s e o golpe ainda estava terminando. Agora o pedido fica guardado 0,38 s (`DATA.jumpBuffer`) e o pulo sai assim que o golpe termina. Ao aterrissar, o próximo pulo sai na hora, sem esperar a pose de guarda. Vale também para o convidado no online |
| 99 | Beast Master parecia não pular alto o bastante | 49 | Medido: ele sobe os mesmos 230 px dos outros e desvia dos poderes altos (Nightmare, KOOCD, Blindmen, Gladiator) tão bem quanto o Ninja ou melhor. A impressão vem do jeito que ele aparece pendurado no cipó |
| 100 | Online mais fluido | 49 | Com um convidado, o anfitrião envia 50 quadros por segundo em vez de 30 (`DATA.netFrameMs`, 20 ms). Medido: montar e aplicar cada quadro custa cerca de 1 ms, e cada quadro tem 2 a 3 KB (menos de 1 Mbps). No torneio continua como antes |
| 101 | O CARREGANDO é necessário? | 49 | Medido: quase todo o tempo ia em ler e decodificar de novo as imagens a cada luta. Agora as imagens ficam guardadas entre lutas e o menu já prepara as dos lutadores e do cenário escolhidos. Repetir a luta ficou uns 35% mais rápido no teste, e a fila de arquivos fica vazia. Para não pesar no iPhone/iPad, o jogo guarda só a escolha atual. O texto CARREGANDO só aparece se passar de 0,25 s |
| 102 | No online, o convidado via textos em húngaro misturados com português | 49 | O anfitrião manda o texto original, e cada celular traduz para o idioma escolhido nele |
| 103 | O convidado sentia atraso para andar e pular | 49 | O convidado mede quanto tempo leva a ida e volta até o anfitrião. Ao andar ou pular, o lutador dele já se move na tela, e quando a resposta do anfitrião chega o desenho se encaixa suavemente na posição real. Medido com atraso artificial (uns 175 ms de ida e volta): o pulo aparece em 0,12 s em vez de 0,39 s, e o andar em 0,07 s em vez de 0,46 s. Parado, a posição fica exatamente a do anfitrião. A previsão não age se o lutador estiver ocupado (golpe, apanhando, defendendo), para não mostrar um pulo que não vai acontecer. Dá para desligar com `DATA.predict=false`. Golpes e acertos continuam vindo do anfitrião |
| 104 | Dá para jogar online em redes diferentes? | 49 | Na maioria dos casos sim: o código serve para qualquer internet, não só o mesmo Wi-Fi. A conexão é direta entre os celulares, com um servidor do Google (STUN) ajudando os dois a se acharem. Pode falhar quando as duas redes bloqueiam ligação direta, como algumas operadoras de 4G/5G ou Wi-Fi de empresa. A solução seria um servidor de retransmissão (TURN), que exige criar uma conta num serviço como Metered ou Cloudflare. Fica no backlog |
| 105 | Janela do online confusa (o sobrinho criava a sala e depois tentava entrar com o código) | 50 | A janela agora vai em passos. Primeiro só aparecem dois botões grandes: 🏠 CRIAR SALA e 🔑 ENTRAR NA SALA DO AMIGO. Quem cria vê só o código grande, 📲 CONVIDAR PELO WHATSAPP e CANCELAR, sem nenhum campo para digitar código. Quem vai entrar vê só o campo do código, ENTRAR e VOLTAR. Se errar o código, continua no mesmo passo com o aviso. Conectado, a janela fecha; tocando em ONLINE de novo aparece SAIR DA SALA |
| 106 | Convidar quem está em outra casa | 50 | O botão 📲 CONVIDAR PELO WHATSAPP abre o compartilhar do celular (WhatsApp ou outro) com a mensagem e um link do site com o código da sala (`?sala=CÓDIGO`). Quem abre o link vê "Você foi convidado para a sala …" na abertura; ao tocar em JOGAR, o jogo vai sozinho para o online e entra na sala. No Android, se o jogo foi instalado pelo Chrome, o link costuma abrir direto no app. Senão, abre no Chrome e funciona igual |
| 107 | Escrever WINNER certo | 51 | A tela de vitória mostrava "WINER!" e agora mostra "WINNER!". Na galeria, a legenda do desenho do Dr. Kabum × Gladiator continua "WINER!", como está escrito no desenho |
| 108 | Online não conectava no mesmo Wi-Fi (roteador separa os celulares) | 52 | Retransmissão (TURN) quando a ligação direta falha; envia menos quadros quando retransmite |
| 109 | Sem saber por que não conecta | 52 | Botão 🔍 TESTAR CONEXÃO e motivo da falha na tela (navegador bloqueando, sem internet, retransmissão) |
| 110 | Queda de conexão ao trocar de app | 52 | Reconexão automática ao voltar para o jogo |
| 111 | Torneio confuso para crianças | 52 | Janela passo a passo: CRIAR ou ENTRAR, convite pelo WhatsApp, entra sozinho pelo link |
| 112 | Sobrinho saía sem querer | 52 | Pergunta "Sair?" com NÃO, FICAR / SIM, SAIR |
| 113 | Torneio com poucas pessoas cheio de "passa direto" e sem SAIR nas chaves | 54 | 3–5 pessoas: todos contra todos + final; 6–8: dois grupos + semifinal + final; 9–16: chaves; botão ✖ SAIR a qualquer hora |
| 114 | Difícil saber qual lutador é o seu | 53 | Rosto do lutador ao lado da barra de vida + ▼ VOCÊ em cima do seu boneco (só na sua tela) |
| 115 | Online travando, principalmente em iPhone e no torneio com 6 | 54 | Cada pacote tinha ~6,5 KB (placar e sombras redesenhados e reenviados a cada quadro): agora ~2 KB; fila controlada; movimento suave; Full HD |
| 116 | Seta VOCÊ aparecia mesmo com lutadores diferentes | 54 | Seta só quando os dois usam o mesmo lutador; o VOCÊ/CPU no placar continua |
| 117 | Objetos que ficavam “presos” na tela do convidado quando ele entrava na luta | 54 | O organizador manda a cena completa quando o convidado fica pronto |

### 🔜 Próximos (prioridade)

| # | Item | Depende de |
|---|---|---|
| 33 | **Narrador com a voz do sobrinho** ("ROUND 1", "LUTE!", "K.O.!", "WINER!", nome de cada lutador) | Gravação dele (celular + Audacity) |
| 34 | Grito de cada personagem no especial | Gravação |
| 35 | **X.MAX** jogável (raios, rápido) | Arte das poses |
| 38 | Pose de vitória própria na tela WINER | Arte `win` de cada lutador |
| 39 | Menu de som com 3 volumes (música / efeitos / voz) | — |
| 40 | **Cenários em 4K**: os novos chegaram com 2172×724 (o app pode reduzir imagens enviadas como foto) | Mandar os originais como **arquivo** (anexo de documento), não como foto |
| 48 | Kitchen: deixar com mais cara de cozinha (fogão, panelas, balcão) | Nova geração do cenário, se quiser |

- Online: controle de videogame também no celular do convidado.
- Online: medir o atraso (ping) e mostrar na tela.

### 📋 Ideias para depois

- Perigos de cenário: estalactite caindo, tubarão passando, facas da cozinha, cipós da selva.
- Chefão do modo história ser um dos **MYTHS** (vampiro, fantasma, Frankenstein, múmia, lobisomem, caveira), quando houver arte.
- MYTHS desbloqueáveis, conquistas e recordes salvos no aparelho.
- Galeria ligada aos personagens: o desenho original aparece ao lado do lutador.
- Câmera lenta no golpe final do K.O.
- Redesenhar o Ninja mais fiel ao desenho (cabelo preto comprido, aura vermelha, kunai).
- Celular em pé: o jogo fica pequeno no meio da tela; o ideal é mostrar "gire o celular".
- Reorganizar os dados para cada personagem ser um bloco único (hoje há ~15 listas por posição, ver seção 7).

### ❓ Perguntas para o sobrinho

1. O que significa o **X laranja** que aparece perto dos lutadores nos desenhos?
2. O nome certo é **KOOCD**, **COOKD** ou **KOOCO**?
3. Qual é o poder do **X.MAX**?
4. Os **MYTHS** são do bem, do mal ou chefes?
5. Qual a frase de vitória de cada um?
6. Quem ele quer colocar nas vagas **CREATIVS**?
7. Topa gravar a voz do narrador?

---

## 4. Testes da Fase 19

Os testes rodaram em navegador automático (Chrome). **Foram 3 rodadas seguidas com 49 de 49 aprovados** e nenhum erro no console. Os 35 testes da Fase 18 continuam valendo e entraram 14 novos.

| Área | Teste | Resultado |
|---|---|---|
| Arquivo | Abre sem nenhum pedido à internet | ✅ |
| Galeria | Tem 13 desenhos · abre o desenho certo · botão próximo · seta do teclado · fecha com Esc · abre pelo menu | ✅ ×6 |
| Menu | Nomes do desenho nos lutadores e nos cenários | ✅ ×2 |
| Contagem | Trava os dois (CPU parada, golpe ignorado) · libera a luta no fim | ✅ ×2 |
| Relógio | Aparece e conta · tempo esgotado decide por vida · placar vai a 1 × 0 | ✅ ×3 |
| Combate | Soco acerta · rasteira passa pela defesa (dano cheio) · especial tira 45 · rastro de dano · pose de aterrissagem · CPU ataca e causa dano | ✅ ×6 |
| Fim de luta | Tela WINER aparece · revanche zera a luta · Pausa → Personagens volta ao menu | ✅ ×3 |
| 2 jogadores | Rótulos mudam · CPU não controla o J2 · J1 bate (F) · J2 bate (K) · J2 anda (setas) · J1 pula (W) · J2 solta especial (O) · vitória diz "JOGADOR 1" | ✅ ×8 |
| Treino | Sem contagem, relógio ∞ · vida não cai | ✅ ×2 |
| Todos os lutadores | Os 11 carregam, batem, chutam, soltam poder, rasteira e especial, cada um num cenário, sem erro | ✅ |
| Celular | Luta roda no celular deitado com os botões de toque | ✅ |
| **Novo · Tela** | No formato do seu celular (2576×1200), a tela acompanha o aparelho sem esticar · resolução dobrada · HUD da direita acompanha a largura | ✅ ×3 |
| **Novo · Sombra** | Aparece embaixo dos dois · diminui no pulo · no K.O. o caído usa a sombra do nocaute | ✅ ×3 |
| **Novo · Cenários** | Escala certa dos lutadores na cozinha, selva, fundo do mar e Nightmare House · sem erro em nenhum dos 4 | ✅ ×8 |
| Controle de videogame | Código pronto, mas **não testado com controle físico** (o navegador automático não tem controle) | ⚠️ testar em casa |
| Tecla Ç (J2) | Mapeada pelo código da tecla; se não funcionar no seu teclado, use o Num 3 | ⚠️ testar em casa |

**O que os testes pegaram nesta fase:**
- Toques muito rápidos de tecla se perdiam quando o jogo rodava devagar. **Era defeito do jogo** e foi corrigido (item 32).
- A primeira versão da sombra não aparecia na placa de vídeo. Foi refeita com outro método (desenhada a cada quadro).
- Duas falhas eram do próprio teste: a CPU atacava no meio da checagem, e faltava uma espera depois do especial. As duas foram corrigidas no teste, sem mexer no jogo.

### Fase 21 (cenários novos)

As duas baterias rodaram de novo com os cenários novos: **49 de 49** (jogo) e **32 de 32** (online), sem erros. Os testes pegaram dois defeitos reais, já corrigidos:
- A luta podia começar com a contagem ainda no "3" quando o aparelho demorava a carregar. Agora ela só começa no "LUTE!" (item 47).
- O relógio podia mostrar 61 por um instante no "LUTE!". Agora o máximo é 60.

### Fase 22 (app instalável e horizonte)

Todas as baterias de novo: **49 de 49** (jogo), **32 de 32** (online) e **14 de 14** (app), sem erros. A bateria do app confere: manifesto, os 3 ícones, o service worker ativo, o jogo guardado, abrir **sem internet**, a luta começar offline, a tela cheia pedida no JOGAR no navegador e, aberto como app, nenhum pedido de tela cheia (logo, sem aviso) e o botão de instalar escondido.

### Fase 23 (história, músicas e especiais)

**128 checagens, todas passando**: 49 do jogo, 32 do online, 14 do app e **33 novas**. As novas conferem:
- as 4 trilhas no arquivo e tocando no navegador, cada cenário chamando a sua;
- o efeito de cada um dos 11 especiais, medido de verdade (dano extra, cura, atordoamento, puxão, empurrão até a parede, teletransporte, barra roubada);
- a campanha inteira: menu sem adversário e cenário, escada, adversários sem repetir, chefão no Difícil, perder e repetir a luta, vencer as 6, tela CAMPEÃO!, ⭐ salva e a dificuldade voltando à escolhida ao sair.

Os testes pegaram um defeito real, já corrigido: o puxão do Cosmic Slime e as ondas do Monster e do Kabum não moviam o rival, porque a física do lutador desfazia o deslize. Agora a física pausa durante o deslize e volta sincronizada no fim.

### Fase 33 (revisão da Fase 32)

**Todas as baterias passando**: 49 do jogo, 32 do online, 16 da sala e das vozes, 33 dos especiais, 23 do torneio, 14 do app, 12 das falas de derrota, 4 da contagem, 4 da música do menu e **12 novas**. As novas conferem a resolução para telas de 540, 1080 e 2160 px, o celular com limite de textura 2048, o chicote e o balanço do cipó, o jacaré e o polvo.

Os testes que esperavam valores antigos foram atualizados para as escolhas da Fase 32: resolução e escala da cozinha (1,12).

## 4b. Testes do modo online (Fase 20)

Testado com **dois celulares simulados** no Chrome, com tamanhos de tela diferentes e um servidor de salas local. **32 de 32 aprovados**, sem erro nos dois aparelhos.

| Área | Testes | Resultado |
|---|---|---|
| Sala | Caixa ONLINE aparece · LUTAR bloqueado sem sala · código de 4 letras · LUTAR bloqueado até o convidado entrar · convidado entra (até com o código em minúsculas) · só o anfitrião começa | ✅ ×7 |
| Escolhas | Lutador do convidado aparece no anfitrião · fase do anfitrião aparece no convidado · convidado não muda a fase | ✅ ×3 |
| Luta | Convidado entra junto · recebe a cena · anda · pula · golpe do convidado acerta · golpe do anfitrião acerta · vida igual nos dois · botão ESPECIAL acende no convidado · especial do convidado tira 45 · botão de toque GOLPE funciona | ✅ ×10 |
| Pausa | Pausar no convidado pausa os dois · continuar retoma | ✅ ×2 |
| Fim | Vitória no anfitrião · derrota no convidado, sem revanche · revanche leva os dois · cena volta depois da revanche | ✅ ×4 |
| Saída | Convidado sai e o anfitrião volta ao menu · os dois continuam na sala · nova luta pela mesma sala · se o anfitrião fecha, o convidado é avisado | ✅ ×4 |
| Erros | Sem erros no anfitrião · sem erros no convidado | ✅ ×2 |
| **Dois celulares reais no Wi-Fi** | Não dá para testar daqui | ⚠️ testar em casa |

**Achados:** dei a um método da tela do convidado um nome que o motor do jogo já usa (`make`), e por isso o convidado não desenhava nada. Corrigi. Aqui sem placa de vídeo os dois "celulares" rodam a uns 15 quadros por segundo, então os tempos dos testes foram ajustados a isso. Num celular de verdade roda bem mais rápido.

## 5. Seção extra · Galeria dos desenhos

Abre pelo botão **🖼 EXTRA · GALERIA DOS DESENHOS** na tela de abertura e no menu de personagens. Para navegar, toque no desenho e use as setas (na tela ou no teclado) ou deslize o dedo. Esc fecha.

As fotos foram endireitadas e recortadas rente ao papel, sem chão aparecendo, no mesmo padrão do logo da abertura.

| # | Desenho | Tipo |
|---|---|---|
| 1 | BLINDMEN | Retrato do lutador novo (destaque) |
| 2 | THE KITCHEN | Cenário |
| 3 | THE JUNGLE | Cenário |
| 4 | UNDER SEA | Cenário |
| 5 | NIGHTMARE HOUSE | Cenário |
| 6 | COSMIC SLIME × ROCK | Cena de luta |
| 7 | BEAST MASTER × ROBOSS | Cena de luta |
| 8 | NIGHTMARE MAKER × NINJA | Cena de luta |
| 9 | DR. KABUM × GLADIATOR | Cena de luta (com o "WINER") |
| 10 | COOKD × MONSTER | Cena de luta |
| 11 | SUPER FIRE HANDS GO | Ficha completa de personagens |
| 12 | Personagens · parte 1 | Detalhe da ficha |
| 13 | Personagens · parte 2 | Detalhe da ficha |

**Para adicionar um desenho novo:** tire a foto de cima, com o papel inteiro aparecendo, e me mande. Eu endireito, recorto e incluo.

---

## 6. Ajustes de balanceamento (valores atuais)

| Item | Valor |
|---|---|
| Vida | 200 |
| Soco / 2º soco | 5 |
| Chute | 7 a 14 (depende do lutador) |
| Rasteira | 8 (passa pela defesa) |
| Poder | 10 |
| Especial | 45 (`DATA.superDamage`) |
| Tamanho dos lutadores por cenário | cozinha 1,24 · selva 1,12 · fundo do mar 1,12 · Nightmare House 1,0 (`DATA.stageScale`) |
| Dano ao defender | 20% |
| Tempo de round | 60 s (`DATA.roundSecs`) |
| CPU Fácil / Normal / Difícil | dano ×0,75 / ×1 / ×1,12 · defesa reativa 4% / 16% / 32% |

---

## 6a. Como instalar como app (sem o aviso de tela cheia)

1. Abra **https://martinsrobi.github.io/super-fire-hands-go/** no Chrome do celular.
2. Toque em **📲 INSTALAR COMO APP** na abertura (ou no menu ⋮ do Chrome → **Instalar app** / **Adicionar à tela inicial**).
3. Abra sempre pelo ícone do logo na tela inicial: já abre deitado, em tela cheia e sem o aviso.

Quando o jogo for atualizado, o app pega a versão nova sozinho na próxima vez que abrir com internet.

## 6c. Efeito único de cada especial (Fase 23)

| Lutador | Especial | Efeito (se acertar sem defesa) |
|---|---|---|
| BLINDMEN | FIRE HANDS | **QUEIMANDO!** 3 queimaduras de 5 em 1,5 s |
| NINJA | BLAZING PALM | **TELETRANSPORTE!** aparece atrás do rival |
| NIGHTMARE MAKER | TWIN BLADE | **LÂMINA DUPLA!** segundo corte de 12 |
| BEAST MASTER | WILD ALLIANCE | **CURA DA MATILHA!** recupera 18 de vida |
| ROBOSS | VOLT STRIKE | **ATORDOADO!** rival fica parado 1,7 s |
| DR. KABUM | KABUM! | **EXPLOSÃO!** +8 e empurra o rival |
| COSMIC SLIME | COSMIC GRAB | **PUXÃO CÓSMICO!** puxa o rival para perto |
| GLADIADOR | HEAVY CHOP | **GOLPE ESMAGADOR!** +14 (compensa o alcance curto) |
| KOOCO | KITCHEN SMASH | **ROUBOU O ESPECIAL!** zera a barra do rival e enche a sua |
| MONSTRO | TIDAL CRUSH | **ONDA GIGANTE!** leva o rival até a parede (+6 na batida) |
| ROCK | SEISMIC SLAM | **TERREMOTO!** tela tremendo e rival derrubado por 1,1 s |

Os nomes dos efeitos podem ser trocados pelos que o sobrinho inventar.

## 6d. Como fazer um torneio (Fase 27)

1. Todos abrem o jogo, tocam em JOGAR e escolhem **🏆 TORNEIO**.
2. Cada um digita o **nome**. O organizador toca em **CRIAR TORNEIO** e passa o código de 4 letras.
3. Os outros digitam o **código** e tocam em **ENTRAR** (até 16 pessoas). Cada um escolhe o lutador nas cartas.
4. O organizador toca em **COMEÇAR TORNEIO**. As chaves aparecem para todos.
5. A cada luta, o organizador toca em **▶ COMEÇAR PRÓXIMA LUTA**. Os dois da vez lutam e o resto assiste.
6. No fim aparece o **CAMPEÃO** e o organizador pode começar um **NOVO TORNEIO**.

Dica: o celular do organizador roda as lutas e transmite para todos. É melhor usar o aparelho mais novo, carregando e no Wi-Fi.

## 6b. Como jogar online

1. Os dois abrem **https://martinsrobi.github.io/super-fire-hands-go/** no celular (cada um no seu) e tocam em **JOGAR**.
2. No menu, os dois tocam em **🌐 ONLINE**.
3. Um toca em **CRIAR SALA**. Aparece um código de 4 letras (ex.: `MP6T`).
4. O outro digita o código e toca em **ENTRAR**.
5. Cada um escolhe o seu lutador. Quem criou a sala escolhe a fase e toca em **LUTAR ONLINE**.

Os dois precisam de internet só para se conectar. Depois disso a luta passa direto de um celular para o outro (no mesmo Wi-Fi, com atraso mínimo). Se a sala não conectar, crie de novo; o código vale enquanto a tela de quem criou estiver aberta.

## 7. Notas técnicas (para quem for mexer)

- **Estrutura do arquivo:** HTML + CSS → Phaser embutido → `const DATA={…}` (imagens WebP, sons MP3, galeria) → código do jogo.
- **Tela:** a largura lógica `GW` vai de 960 a 1280 conforme o formato do aparelho; `RES` = 2 em telas de alta densidade (câmera com zoom 2). Tudo que fica fixo na tela usa `this.cx` (centro) e `this.dxR` (deslocamento do lado direito).
- **Cenários:** `DATA.assets.panorama` tem os 4 cenários empilhados (2172×2896); a ordem está em `DATA.assets.stage_*`.
- **Lutador novo:** além de entrar em `DATA.profiles`, o id precisa ir para a lista `arts` e ganhar um valor em cada lista indexada por posição: `socket` (chão e ar), `airSpeed`, `stepVertical`, `kickAccent`, os 5 vetores do `kick`, a largura do `ultimate`, o `knock` do `reactHit`, o `w` e o `color` do `contact`, a frequência do `audio.play`, o `moves` e o som `hitN`. O BLINDMEN é o índice 10 e serve de modelo.
- **Poses usadas:** guard, walk ×4, windup, attack, hit (2º soco), kick, special, block, crouch (aterrissagem e rasteira), low (rasteira), jump, air, recovery, recoil, fall, ko (+ charge no BLINDMEN).
- **Online:** PeerJS 1.5.4 embutido (WebRTC). O servidor de salas público `0.peerjs.com` só faz a apresentação; a sala se chama `sfhg-<CÓDIGO>`. O anfitrião roda a cena `fight` e envia a lista de objetos da tela (posição, imagem, texto, desenhos) a 30 por segundo, só com o que mudou. O convidado roda a cena `Mirror`, que redesenha esses objetos e envia os comandos. Para testar com um servidor local: `?peer=127.0.0.1:9000`.
- **Áudio:** música → filtro (Under Sea) → compressor. A tensão de vida baixa muda a velocidade da faixa de batalha.

---

## 8. Cenários novos em alta resolução (quando quiser)

A ampliação por IA deixou os cenários mais nítidos, mas o ideal é gerar de novo no mesmo lugar onde você fez os bonecos. Use estas regras para cada um dos 4:

- **Tamanho:** 3440 × 1240 px (formato bem largo, porque a câmera anda para os lados).
- **Chão:** plano, ocupando o terço de baixo da imagem, com a linha onde o chão encontra a parede a uns **60% da altura**, que é onde os pés dos lutadores ficam.
- **Escala:** câmera mais afastada, com os móveis e objetos menores. Uma porta deve ter mais ou menos a altura de 1,5 lutador.
- **Centro livre:** nada grande no meio da imagem; os elementos marcantes ficam nas laterais e no fundo.
- **Sem personagens e sem texto**, no mesmo estilo de pintura dos lutadores.
- **Base:** use os desenhos dele (THE KITCHEN, THE JUNGLE, UNDER SEA, NIGHTMARE HOUSE) como referência.

Quando mandar as imagens, eu encaixo no jogo e reajusto o tamanho dos lutadores em cada cenário.

## 9. Frases para gravar com o sobrinho

Gravar no gravador do celular ou no WhatsApp e mandar como **arquivo** (+ → arquivo). O microfone de ditado transforma a fala em texto e o som se perde. Pode ser tudo num áudio só, com uma pausa entre as falas. Num lugar quieto, celular a um palmo da boca, falando alto como locutor de fliperama.

**Narrador**
- [ ] "Round 1" · [ ] "Round 2" · [ ] "Round final"
- [x] "1, 2, 3, já!" (gravado na Fase 24, teste)
- [ ] "K.O.!" · [ ] "Winner!" · [ ] "Perfeito!" · [ ] "Tempo esgotado!"

**Modo história**
- [ ] "Luta 1"… "Luta 5" · [ ] "Chefão final!" · [ ] "Campeão!"

**Nome de cada lutador** (tela de escolha)
- [ ] BLINDMEN · [ ] NINJA · [ ] NIGHTMARE MAKER · [ ] BEAST MASTER · [ ] ROBOSS · [ ] DR. KABUM · [ ] COSMIC SLIME · [ ] GLADIADOR · [ ] KOOCO · [ ] MONSTRO · [ ] ROCK

**Especiais** (nome + um grito)
- [ ] "Fire Hands!" · [ ] "Blazing Palm!" · [ ] "Twin Blade!" · [ ] "Wild Alliance!" · [ ] "Volt Strike!" · [x] DR. KABUM: risada (sobrinha, Fase 25) · [x] MONSTER: "Água!" (sobrinho, Fase 25) · [x] COSMIC SLIME: "Ai, que nojo!" (Fase 27) · [ ] "Heavy Chop!" · [ ] "Kitchen Smash!" · [ ] "Tidal Crush!" · [ ] "Seismic Slam!"

**Golpes de quem bate** (2 ou 3 jeitos de cada, para não repetir)
- [ ] Soco: "Rá!", "Iá!" · [ ] Chute: "Hiá!" · [ ] Golpe forte: "Háááá!" · [ ] Rasteira: "Toma!"
- [ ] Pulo: "Hup!" · [ ] Poder (bola de energia): "Vai!" · [ ] Carregando o especial: "Hmmmmm..." (comprido)

**Quem leva o golpe**
- [ ] Golpe fraco: "Ai!", "Uh!", "Ugh!" · [ ] Golpe forte: "Aaai!" · [ ] Especial: "Aaaaaah!" (comprido)
- [ ] Defendeu: "Não passa!" ou "Ha, errou!" · [ ] Caiu no chão: "Ufff!"

**Fim do round**
- [ ] Perdeu (K.O.): "Nããããão!" · [ ] Vitória: "Eu venci!", "Fácil!", uma risada · [ ] Provocar: "Vem!", "Só isso?"

**Abertura e menu**
- [ ] "Super Fire Hands Go!" (gritando, na tela do logo) · [ ] "Escolha seu lutador!" · [ ] "Escolha o cenário!"

**Voz de cada lutador** (opcional): uma frase de vitória por lutador. Com efeito, a mesma voz vira várias: grave para MONSTER e ROCK, robótica para ROBOSS, com eco para NIGHTMARE MAKER, borbulhando para COSMIC SLIME.

Aqui eu corto cada fala, tiro o ruído, igualo o volume e dou o efeito de locutor.
