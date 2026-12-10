# Resumo para a sessão "10 - OpenBot e automações" (10/12/2026)

Pedido: o que a sessão "11 - criador de UGC Clara" decidiu sobre agentes no papel do
ManyChat. Plano completo: `setor-de-modelagem/plano-atendimento-crescimento.md`.
Fluxo ManyChat da Duda: `setor-de-modelagem/duda-do-studio/manychat-quero.md`.

## 1. O que os agentes fariam

- **Instagram (igual ao ManyChat):**
  1. comentário com palavra-chave → resposta pública (3 variações sorteadas);
  2. resposta privada com botão "Quero o link";
  3. no clique, confere se a pessoa segue (`is_user_follow_business`); se não
     segue, pede para seguir com o botão "Já segui" (2 tentativas, depois entrega);
  4. link com UTM por conta e vídeo;
  5. lembrete opcional em 24 h.

  O mesmo fluxo vale para respostas de story.
- **Não discutido:** boas-vindas a novos seguidores. A API não manda DM para quem
  só seguiu sem interagir.
- **TikTok:** só resposta pública automática por vídeo (não existe DM automática),
  apontando para o link na bio, mais as respostas automáticas nativas de DM do
  TikTok, configuradas à mão no app.
- **3 agentes novos no OpenBot (Diretor Geral):**
  - **ATENDIMENTO:** cuida da aba "Automações" da Planilha do time; liga a
    automação de cada vídeo "Comenta X" do Estúdio; texto novo só com o "sim" do dono.
  - **CRESCIMENTO:** métricas diárias por conta às 8h e resumo toda segunda.
  - **SAÚDE DAS CONTAS:** confere conexão, webhooks e queda de alcance; conta nova
    legítima segue uma rampa de 4 semanas.

## 2. Caminho técnico

- **Instagram:** bot próprio, serviço "bot-instagram" no **Render**, com a **API
  oficial da Meta** (Instagram Login; webhooks `comments`, `messages`,
  `messaging_postbacks`).
  - Configuração lida da Planilha do time; o OpenBot comanda.
  - Um app só no Meta for Developers (Candeia Tec), sem revisão da Meta enquanto
    forem só contas próprias.
  - Chaves só no cofre do OpenBot e no Render.
  - Depois de testado, substitui o ManyChat e as regras de AutoDM do Upload-Post.
- **TikTok:** Upload-Post `start_autodm` com `platform: tiktok`, por vídeo, por
  15 dias.
- **ManyChat Pro:** o Solano ia assinar para a Duda. A sugestão foi esperar o
  teste do bot próprio.

## 3. Perfis e palavras-chave

- **Instagram (todas as contas próprias):** plannerorganiza, tamaraorganiza,
  comecarcomoorganizer (Clara), organizerquevende, organizerquelucra,
  meustudioemdia, belezaquelucra_pro (Duda), agendamanicure_pro,
  lashdeagendacheia, enxovalemdia, maedeprimeiraviagem.lista, vidaemmetodo01,
  freimiguellucero.
- **TikTok conectado:** PlannerOrganiza, Tamaracavalcante, Meustudioemdia,
  enxovalemdia, vidaemmetodo01, FreiMiguelLucero.
- **Palavra nova:** "QUERO", começando pela Duda (@belezaquelucra_pro, Meu Studio
  em Dia). Link: meustudioemdia.com.br com `utm_campaign=comente_quero`. A DM diz
  que o link de agendamento é do plano PRO e que dá para testar com 10
  agendamentos grátis, sem cartão.
- **Regras do Upload-Post ainda ativas** (criadas fora desta sessão):
  - "planner"/"planer" em PlannerOrganiza, Tamaracavalcante, organizacaoquevende,
    organizerquelucra e comecarcomoorganizer;
  - "afiliada"/"afiliado"/"afiliadas" em PlannerOrganiza e Tamaracavalcante;
  - "livro" no FreiMiguelLucero (pausada).

## 4. Estado

- **Pronto:**
  - o plano;
  - as instruções dos 3 agentes (no fim do plano);
  - o fluxo ManyChat da Duda;
  - o pedido do vídeo UGC da Duda para o Estúdio
    (`duda-do-studio/pedido-estudio-openbot.md`: 20 s, gancho "Eu perdia cliente
    porque demorava pra responder", "Comenta QUERO", Reels e Story na
    @belezaquelucra_pro).
- **Testado e desfeito:** a regra "quero" do Upload-Post na belezaquelucra foi
  testada em 09/12 (1 DM enviada, sem erro) e **excluída a pedido do Solano**
  para usar o ManyChat. Hoje nenhum "quero" da Duda tem resposta automática.
- **Pendente:**
  1. o Solano criar o app na Meta e conectar as contas;
  2. escrever o bot-instagram e subir no Render;
  3. testar na Duda;
  4. criar as abas Automações / Atendimento-log / Crescimento na Planilha;
  5. criar os 3 agentes no OpenBot;
  6. desligar as regras antigas e o ManyChat depois do teste.

  O vídeo da Duda ainda não foi produzido.
- **Decisões do Solano:**
  - fazer para todas as contas, com o OpenBot comandando;
  - incluir o TikTok;
  - usar "QUERO" como chamada;
  - excluir a regra "quero" do Upload-Post;
  - ManyChat Pro para a Duda (pode ser dispensado pelo bot próprio).
- **Fora do escopo:** recriar conta banida para driblar banimento e "aquecimento"
  por robô (curtir, seguir ou comentar em perfis alheios). No lugar disso, o agente
  Saúde orienta o pedido de revisão e segue uma rampa segura para contas novas
  legítimas.
