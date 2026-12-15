@AGENTS.md

# Projeto do Solano neste repositório (fork público do REA)

Trabalho no PC: ver bicalho743/meu-enxoval-em-dia/docs/CLAUDE-NO-PC.md

**Atenção: este repositório é PÚBLICO.** Não suba prints, e-mails, saldos de
conta nem nada pessoal.

## O que é

- **Não é um app de loja.** É uma cópia do REA (ferramenta de engenharia reversa,
  servidor MCP em Node/TypeScript) usada para analisar o app "Viral" e montar o
  **Setor de Modelagem**: um agente no OpenBot que cria influencers sintéticos
  (rosto, voz, roteiro, vídeo e postagem).
- Sem bundle/package, App Store Connect, Codemagic, Expo, RevenueCat, Supabase
  ou Render. Não há build nem envio para lojas.
- Serviços usados (todos pelos conectores do claude.ai, mesma conta):
  **Kairogen** (imagens e voz; plano Essential, sem vídeo), **Viral**
  (viral.doti.gg, vídeo com lipsync; plano Starter), **UploadPost** (postagem).

## Onde está cada coisa

- `setor-de-modelagem/analise-viral.md`: o que descobrimos sobre o Viral e os custos.
- `setor-de-modelagem/agente-openbot.md`: instruções para colar no Bot do OpenBot.
- `setor-de-modelagem/clara-organiza/ficha.md`: ficha, voz e bíblia de imagens.
- `setor-de-modelagem/clara-organiza/pedido-estudio-openbot.md`: pedido do Reel "Preço mínimo" para o OpenBot e o plano B.
- `setor-de-modelagem/clara-organiza/imagens/`: imagens da versão 2 (as da versão 1 em `versao-1-morena/`), e os rostos não
  escolhidos (prévias; originais no CDN do Kairogen, links na ficha).
- `setor-de-modelagem/duda-do-studio/`: perfil de nicho do Meu Studio em Dia (ficha e imagens).
- `setor-de-modelagem/frei-miguel/`: roteiros da semana 1 do Frei Miguel no TikTok e pedido para o OpenBot.
- `setor-de-modelagem/plano-atendimento-crescimento.md`: plano do bot de comentário→DM próprio (API da Meta, Render) e dos agentes Atendimento, Crescimento e Saúde no OpenBot.
- `setor-de-modelagem/ferramentas/`: scripts usados na análise do APK.
- Para rodar o REA: `npm ci` e `npm run build:cached` (Node 22, ver `.nvmrc`).

## Onde paramos (01/12/2026)

**Pronto**
- Análise do Viral (`analise-viral.md`) e agente Setor de Modelagem para o
  OpenBot (`agente-openbot.md`).
- **Clara Organiza, versão 2 (28/11):** mulher comum de ~45 anos, cabelo loiro
  escuro ondulado, blazer taupe, closet de fundo. Bíblia de 5 imagens completa
  (`clara-organiza/imagens/`, links em `ficha.md`) e **foto de perfil quadrada**
  `imagens/perfil-clara-1080.jpg` (30/11, já entregue).
- **Voz:** **Sirlene Correa**, Kairogen `eabgQyq9no9rW5ZiGiaZ`, modelo `eleven-v4`.
- Versão 1 (morena, voz Juliana) guardada em `clara-organiza/versao-1-morena/`.
- Gasto total no Kairogen com a Clara: 54 créditos (≈ R$ 9,50).

**Publicado**
- **Reel "Preço mínimo", nova versão: feita pelo Estúdio do OpenBot e publicada**
  em 30/11 às 11:01 (Brasília) no @comecarcomoorganizer:
  https://www.instagram.com/reel/DgXkgnxga8S/ , mais 7 stories entre 11:05 e
  11:11. O original saiu em 28/11 (https://www.instagram.com/reel/DgSa2EupUDt/).
  Os dois foram enviados pelo OpenBot via API do Upload-Post, não por uma sessão
  do Claude. A produção dos vídeos da Clara fica com o OpenBot; esta sessão
  cuida da ficha, da bíblia e das decisões. O pedido usado está em
  `clara-organiza/pedido-estudio-openbot.md` (o plano B de lá não foi usado).

**Em andamento (01/12)**
- **Duda do Studio:** perfil de nicho do Meu Studio em Dia. **A conta dela é o
  @belezaquelucra_pro** (Upload-Post: `belezaquelucra`), que posta UGC em primeira
  pessoa desde 04/12. Em 09/12 a conta já aparece como **@duda_do_studio** nos
  links de story (o Upload-Post ainda mostra o @ antigo).
  **Publicado em 09/12 às 20:50 (Brasília):** Reels de 19 s "Comenta QUERO"
  (https://www.instagram.com/reel/DgvzJFDNdWH/) e o mesmo vídeo no Story.
  Automação "quero" recriada no Upload-Post às 20:48 por outra sessão/OpenBot
  (`rule_ec4ebbec39c042f99ae271a3`, só DM, sem resposta pública); até 10/12 de
  manhã, 0 disparos.
  Rosto escolhido (rascunho B, recriado no Nano Banana 2) e voz **Alice**
  (Kairogen `xMGbstDe7gGBMg3DqxOc`). Bíblia de 5 imagens completa (gasto: 21
  créditos). Próximo: colar `duda-do-studio/pedido-estudio-openbot.md` no OpenBot
  para o Estúdio fazer o 1º vídeo.

- **Frei Miguel (TikTok, meta 10 mil):** plano e 14 roteiros curtos com ganchos
  fortes em `frei-miguel/roteiros-semana-1.md` (02/12). Produção pelo Estúdio do
  OpenBot (`frei-miguel/pedido-estudio-openbot.md`). Personagem de IA: rótulo de
  IA ligado, sem prometer milagre, sem pedir doação. Falta: métricas reais
  (o conector Upload-Post pediu login de novo em 02/12).

- **Dinheiro em Ordem (14/12, produto próprio da Vida em Método):** kit com 7 planilhas,
  3 desafios para imprimir, 6 e-books (5 de leitura + Planner Semana em Ordem) e 2 bônus.
  Fonte em `setor-de-modelagem/virada-financeira/` (`ferramentas/gerar_planilhas.py`,
  `gerar_pdfs.py` + `imprimir.cjs`, textos em `ebooks/textos/`); arquivos prontos ficam fora
  do git (`planilhas/`, `entrega/`). Artes da área de membros em `area-membros/`.
  Página de vendas em `virada-financeira/site/dinheiro-em-ordem/` (preço "De R$ 197,00 por R$ 29,90" mantido a pedido).
  **No ar desde 15/12:** https://vidaemmetodo.com.br/dinheiro-em-ordem/ (publicada pelo repositório
  `casa_em_ordem`, pasta `dinheiro-em-ordem/`, deploy FTP). Checkout Kiwify: https://pay.kiwify.com.br/7vxvSs6
  (produto criado pelo notebook: 5 módulos, 20 aulas; área Completa com banners não ativada).
  Aplicativo próprio de controle mensal: deixado para depois (14/12).
  Quadrinho "Planilha" do Frei Miguel: 8 quadros prontos em `frei-miguel/quadrinho/`.

**Modelos de imagem (01/12)**
- Moda praia (biquíni) com foto de referência: o **Nano Banana 2** falhou com a
  Clara (créditos devolvidos); o **Seedream 4.5** (`seedream-v4-5`, 3 créditos,
  `size 1440*2560`) gerou a Duda de biquíni na praia sem problema. Usar o Seedream
  para moda praia; o Nano Banana segue para o resto. Plano B: Flux 2 Pro (4 cr).
- Conteúdo sensual ou nu das personagens: não fazer, em nenhuma ferramenta.

**No Viral**
- Influencer **Clara Organiza (id 3102, @clara-organiza)**, criada no site em 27/11,
  ainda com outro rosto (morena de cabelo curto) e sem vídeo nem roteiro.
- Para um vídeo com lipsync pelo Viral: trocar a aparência pela foto base nova
  (`photo_urls`, grátis, **só com o ok**) e escolher uma voz do catálogo do Viral
  (a Sirlene não funciona lá; em 28/11 a busca de vozes deu erro).
- Outros perfis: Cláudia Ordem (3072, bio errada) e Cris Arruma (3073, rascunho).

**Decisões pendentes**
- Trocar ou não o rosto da 3102 no Viral.
- O que fazer com a Cláudia (3072) e a Cris (3073).
- Colar o agente Setor de Modelagem no OpenBot e liberar os MCPs Kairogen, Viral
  e UploadPost.

Branch de trabalho: `ccr-0c31094b-p2ey9m` (não foi para a `main`).
