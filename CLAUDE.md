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
- `setor-de-modelagem/clara-organiza/imagens/`: imagens da versão 2 (as da versão 1 em `versao-1-morena/`), e os rostos não
  escolhidos (prévias; originais no CDN do Kairogen, links na ficha).
- `setor-de-modelagem/ferramentas/`: scripts usados na análise do APK.
- Para rodar o REA: `npm ci` e `npm run build:cached` (Node 22, ver `.nvmrc`).

## Onde paramos (28/11/2026)

- **Pronto:** análise do Viral; agente Setor de Modelagem escrito.
- **Clara Organiza, versão 2 (28/11):** rosto novo, mais comum, de ~45 anos e
  cabelo loiro escuro (rascunho C, recriado no Nano Banana 2), e voz
  **Sirlene Correa** (Kairogen `eabgQyq9no9rW5ZiGiaZ`, modelo `eleven-v4`).
  A versão 1 (morena, voz Juliana) está em `clara-organiza/versao-1-morena/`.
  Bíblia da versão 2 completa (5 imagens). Gasto total no Kairogen: 54 créditos.
- **No Viral:** a influencer agora é **Clara Organiza (id 3102,
  @clara-organiza)**, criada no site em 27/11 (a 3092 não existe mais). Outros
  perfis: Cláudia Ordem (3072, bio errada) e Cris Arruma (3073, rascunho).
- **Próximo passo: o 1º vídeo (pelo Viral; o Kairogen Essential não faz vídeo)**
  1. trocar a aparência da 3102 pelo meio-corpo da versão 2 (`photo_urls`,
     grátis), **se você confirmar** que pode substituir o rosto atual dela;
  2. escolher uma voz do catálogo do Viral parecida com a Sirlene (em 28/11 a
     busca deu erro; tentar de novo);
  3. aprovar o 1º roteiro (rascunho em `clara-organiza/ficha.md`);
  4. gerar imagem (23 cr) + áudio + vídeo no modo `normal`, com custo cotado antes.
- **Reel "Preço mínimo"** (@comecarcomoorganizer, 28/11 11:01 BRT): feito e
  publicado pelo agente **Estúdio do OpenBot** (via API do Upload-Post), não por
  uma sessão do Claude. Nova versão com a Clara loira + voz Sirlene: pedir ao
  Estúdio no OpenBot (mensagem pronta na conversa de 28/11).
- **Decisões pendentes:** o que fazer com a Cláudia e a Cris; colar o agente no
  OpenBot e liberar os MCPs Kairogen, Viral e UploadPost.
- Branch de trabalho: `ccr-0c31094b-p2ey9m` (não foi para a `main`).
