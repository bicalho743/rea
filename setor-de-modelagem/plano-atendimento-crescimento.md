# Plano: Setor de Atendimento e Crescimento (todas as contas), comandado pelo OpenBot

09/12/2026. Objetivo: o que o ManyChat faz (comentário → resposta pública → DM com
botão → pedir para seguir → link), em **todas as contas**, mais o acompanhamento
de crescimento e da saúde das contas, tudo comandado pelo OpenBot.

## O que já existe hoje

- **OpenBot no PC** (`C:\Users\solan\OpenBot\Shared\`), com o organograma da
  Candeia Tec: Diretor Geral, Gestor de Anúncios, Analista, Revisão, Rastreamento
  e o **Estúdio** (vídeos). Regras gerais em `manuais\CANDEIA-TEC-COMO-FUNCIONA.txt`:
  nada sem o "sim" do dono para publicar/enviar/gastar; só contas próprias e planos
  legítimos; registrar tudo na **Planilha do time**.
- **Executor** (conectores Google Sheets/Drive/Gmail etc.) e consultas ao
  **Upload-Post** (só leitura) em `candeia-tec\ferramentas\LEIA-ME.md`.
- **Upload-Post (plano Basic)**: 15 perfis; 500 DMs/dia; regras de DM por palavra
  (já ativas: "planner" e "afiliada" em várias contas; "livro" pausada no Frei).
- **Render**: já hospeda a landing do Planner.

### Contas (Upload-Post, 09/12)

| Perfil | Instagram | Outras redes | Produto |
|---|---|---|---|
| PlannerOrganiza | @plannerorganiza | TikTok, YouTube, Facebook | Planner Organiza |
| Tamaracavalcante | @tamaraorganiza | TikTok, YouTube | marca pessoal |
| comecarcomoorganizer (Clara) | @comecarcomoorganizer | Facebook | Planner Organiza |
| organizacaoquevende | @organizerquevende | — | Planner Organiza |
| organizerquelucra | @organizerquelucra | — | Planner Organiza |
| Meustudioemdia | @meustudioemdia | TikTok, YouTube, Facebook | Meu Studio em Dia |
| belezaquelucra (Duda) | @belezaquelucra_pro | — | Meu Studio em Dia |
| agendadamanicure | @agendamanicure_pro | — | Meu Studio em Dia |
| lashdeagendacheia | @lashdeagendacheia | — | Meu Studio em Dia |
| enxovalemdia | @enxovalemdia | TikTok, YouTube | Enxoval em Dia |
| maedeprimeiraviagem | @maedeprimeiraviagem.lista | — | Enxoval em Dia |
| @vidaemmetodo01 | @vidaemmetodo01 | TikTok, YouTube, Facebook | MultiplicaMente |
| FreiMiguelLucero | @freimiguellucero | TikTok, YouTube, Facebook | conteúdo católico |
| enxovalsemexagero1, quartinhodobebe_ideias | — (só TikTok, sem conta ligada) | | Enxoval em Dia |

## Arquitetura proposta

```
OpenBot (Diretor Geral)
 ├─ Agente ATENDIMENTO ──> lê/edita a aba "Automações" da Planilha do time
 │                          (conta, palavra, resposta pública, DM, link, UTM, ligado?)
 │                          └─> Serviço "bot-instagram" no Render (sempre ligado)
 │                               └─> API oficial da Meta (webhooks de comentário/DM/story)
 ├─ Agente CRESCIMENTO ───> todo dia lê Upload-Post analytics + insights da Meta
 │                          └─> aba "Crescimento" (seguidores, alcance, posts, DMs, cliques)
 ├─ Agente SAÚDE ─────────> confere se cada conta está conectada, recebendo eventos,
 │                          sem restrição; avisa o dono no mesmo dia
 └─ Estúdio (já existe) ──> produz os vídeos; o Atendimento liga o "QUERO" de cada vídeo
```

### 1. Serviço "bot-instagram" (Render)

- **Um app** no Meta for Developers (dono: a Candeia Tec), com Instagram Login e as
  permissões de mensagens e comentários. Todas as contas são de vocês e os admins
  têm papel no app, então não precisa de revisão da Meta para começar.
- Recebe os webhooks: `comments`, `messages`, `messaging_postbacks` (botões),
  `story` replies.
- Fluxo por palavra-chave (igual ao ManyChat):
  1. resposta pública no comentário (3 variações sorteadas);
  2. resposta privada com botão "Quero o link";
  3. no clique, consulta `is_user_follow_business`; se não segue, pede para
     seguir com botão "Já segui" (2 tentativas, depois entrega assim mesmo);
  4. entrega o link com UTM da conta e do vídeo;
  5. opcional: lembrete em 24 h se não clicou (dentro da janela de 24 h).
- Configuração lida da Planilha do time (o OpenBot muda a planilha; o serviço lê).
- Registro de cada envio na aba "Atendimento-log".
- Tokens e chaves só no cofre do OpenBot / variáveis do Render, nunca na planilha
  nem no chat.
- Limites: respeitar os limites de envio da Meta; parar a conta que der erro de
  permissão e avisar o agente Saúde.
- **Substitui o ManyChat e as regras de DM do Upload-Post** quando estiver testado
  (desligar as antigas para não mandar DM em dobro).

### 1b. TikTok (sem bot próprio: pelo Upload-Post)

O TikTok não permite DM automática para quem comenta, nem conferir se a pessoa
segue. O que dá:

- **Resposta pública automática por vídeo** (Upload-Post `start_autodm` com
  `platform: tiktok`): responde em segundos quem comentar a palavra, alternando até
  5 textos ("Te respondi! O link tá na bio 💅", "Link na bio, corre lá 👀", ...).
  Link em comentário do TikTok **não é clicável**: sempre apontar para a bio.
- Vale **por vídeo** e para **15 dias**; o agente Atendimento liga um monitor para
  cada vídeo com "Comenta PALAVRA" (com o ok do dono) e anota na aba "Automações".
- **Link na bio** obrigatório em cada conta (conferir se o tipo de conta permite).
- **Respostas automáticas nativas de DM** do TikTok (conta comercial: mensagem de
  boas-vindas e respostas por palavra) configuradas à mão no app, conta por conta;
  a chamada vira "Comenta QUERO ou me manda QUERO no direct".
- Contas com TikTok no Upload-Post (09/12): PlannerOrganiza, Tamaracavalcante,
  Meustudioemdia, enxovalemdia, @vidaemmetodo01 (MultiplicaMente), FreiMiguelLucero.
  Perfis só de TikTok ainda sem conta ligada: enxovalsemexagero1, quartinhodobebe_ideias.

### 2. Agente CRESCIMENTO (OpenBot)

Todo dia às 8h: por conta, seguidores (e variação), alcance, visualizações, posts
publicados, comentários "quero", DMs enviadas, cliques no link (UTM). Grava na aba
"Crescimento"; toda segunda manda ao dono os 3 melhores e os 3 piores posts e uma
recomendação de pauta para o Estúdio.

### 3. Agente SAÚDE (no lugar do "aquecimento")

- Confere todo dia: conta conectada no Upload-Post/Meta, webhooks chegando,
  alcance despencando (sinal de restrição), avisos do Instagram.
- **Conta nova** (criada de forma legítima, com dados verdadeiros): plano de
  rampa de 4 semanas, sem automação no começo:
  - semana 1: perfil completo (foto, bio, link, rótulo de IA), 3 a 4 posts,
    nenhum DM automático;
  - semana 2: 1 post por dia, responder comentários à mão;
  - semana 3: liga a automação de comentário → DM;
  - semana 4: ritmo normal.
- **Se uma conta for restrita ou derrubada:** pedir revisão pelo próprio Instagram,
  levantar o que a Meta apontou e corrigir (rótulo de IA, legenda, automação), e
  avisar o dono. O plano B do negócio é não depender de uma conta só: cada marca
  já tem várias redes, domínio próprio e o link do site; capturar e-mail/WhatsApp
  de quem pede o link (com consentimento) protege a audiência.

## O que o sistema NÃO faz

- Não cria contas em massa nem recria conta banida para driblar o banimento:
  isso viola as regras da Meta e do TikTok e costuma derrubar as outras contas
  ligadas ao mesmo dono, celular e cartão.
- Não curte, segue nem comenta em perfis de outras pessoas de forma automática
  ("aquecimento" por robô). A API oficial nem permite comentar em post alheio, e
  ferramentas não oficiais que fazem isso são a causa mais comum de banimento.
- Não manda DM para quem nunca interagiu com a conta.

## Passos e quem faz

1. **Dono:** criar o app no Meta for Developers e conectar as contas (o Claude do
   PC guia tela a tela; chaves direto no cofre do OpenBot e no Render).
2. **Claude (PC):** escrever o serviço `bot-instagram` (repositório próprio,
   privado), subir no Render e testar em 1 conta (Duda).
3. **Claude:** criar as abas "Automações", "Atendimento-log" e "Crescimento" na
   Planilha do time.
4. **OpenBot:** criar os agentes Atendimento, Crescimento e Saúde com as
   instruções abaixo, dando a eles acesso só ao que precisam.
5. Testar na Duda → expandir conta a conta → desligar as regras do Upload-Post e
   o ManyChat.

## Instruções para colar no OpenBot (Diretor Geral)

```
Crie três agentes novos no setor de Marketing, seguindo as regras de CANDEIA-TEC-COMO-FUNCIONA.txt:

1. ATENDIMENTO: cuida das automações de comentário e DM do Instagram de todas as contas próprias. Lê e edita a aba "Automações" da Planilha do time (conta, palavra-chave, 3 respostas públicas, texto da DM, link, UTM, ligado/desligado). Nunca liga uma automação nova nem muda um texto sem o "sim" do dono: mostra a prévia antes. Toda vez que o Estúdio publicar um vídeo com "Comenta PALAVRA", confere se a automação dessa palavra está ligada na conta certa. Nunca manda DM para quem não interagiu, nunca comenta em perfis de outras pessoas. No TikTok (não existe DM automática): para cada vídeo com "Comenta PALAVRA", liga pelo Upload-Post a resposta pública automática daquele vídeo (start_autodm, platform tiktok, até 5 textos alternados apontando para o link na bio), com o ok do dono, e anota na planilha; o monitor dura 15 dias.

2. CRESCIMENTO: todo dia às 8h lê os números de cada conta (Upload-Post e insights do Instagram) e grava na aba "Crescimento": seguidores, variação, alcance, visualizações, posts, comentários com palavra-chave, DMs enviadas, cliques. Toda segunda manda ao dono um resumo com os 3 melhores e 3 piores posts e uma sugestão de pauta para o Estúdio. Só leitura.

3. SAÚDE DAS CONTAS: todo dia confere se cada conta está conectada, se as automações estão recebendo eventos e se houve queda brusca de alcance ou aviso do Instagram. Avisa o dono no mesmo dia. Para contas novas, segue o plano de rampa de 4 semanas (sem automação na semana 1). Se uma conta for restrita, orienta o pedido de revisão e a correção. Nunca cria contas, nunca recria conta banida, nunca usa ferramenta não oficial de curtir/seguir/comentar.
```
