# ManyChat: automação "Comenta QUERO" da Duda (@belezaquelucra_pro)

Substitui a regra do Upload-Post (`rule_c202e140e6e44c43be2a9250`), que só manda
DM. **Quando o fluxo do ManyChat estiver ligado, pausar a regra do Upload-Post**,
senão a pessoa recebe duas DMs.

## Passo a passo (ManyChat Pro)

1. ManyChat → **Settings → Instagram** → conectar a conta **@belezaquelucra_pro**
   (precisa ser conta profissional ligada a uma página do Facebook).
2. No Instagram do celular: **Configurações → Mensagens → Ferramentas conectadas →
   ativar "Permitir acesso às mensagens"**.
3. ManyChat → **Automation → New Automation → Start from scratch**.
4. Gatilho: **"User comments on your Post or Reel"**
   - **Which post:** "Any post or reel" (vale para os atuais e os futuros).
   - **Keywords:** `quero`, `QUERO`, `Quero` (marcar "contains").
   - **Reply to comment publicly:** ligar e colar as 3 variações abaixo (o ManyChat
     sorteia; variar evita parecer robô).
5. Segundo gatilho no mesmo fluxo: **"User replies to your Story"** com a palavra
   `quero` (para o Story do vídeo).
6. Montar a sequência de DMs abaixo.
7. **Set Live.** Testar comentando "quero" com outra conta (que não segue e que segue).
8. Avisar o Claude para **pausar a regra do Upload-Post**.

## Respostas públicas no comentário (sorteadas)

1. Te mandei no direct! 💌
2. Já te enviei, confere a DM 💅
3. Mandei pra você no direct! Qualquer dúvida me chama 😉

## Sequência de DMs

**Mensagem 1 (abertura, com botão):** o Instagram exige que a pessoa toque num
botão antes de receber link.

> Oi! 💅 Vi seu comentário. Quer o link pra conhecer o app que organiza a minha
> agenda?
>
> [Botão: **Quero o link**]

**Condição (depois do botão): "Is following your account"** (verificação de
seguidor do ManyChat).

- **Se SEGUE →** Mensagem 2.
- **Se NÃO segue →**

> Antes, me segue aqui? 🥹 Toda semana eu posto dicas de agenda pra quem atende
> sozinha. Depois de seguir, toca no botão de novo 👇
>
> [Botão: **Já segui**] → volta para a condição.

(Depois de 2 tentativas sem seguir, mandar a Mensagem 2 assim mesmo, para não
travar quem quer conhecer.)

**Mensagem 2 (o link):**

> Aqui está 💜
>
> O Meu Studio em Dia é o app de agenda de quem atende com hora marcada: agenda,
> clientes, lembrete pelo WhatsApp e financeiro num lugar só.
>
> No plano PRO você ganha o link de agendamento: a cliente escolhe o serviço, o
> dia e o horário livre, e o pedido cai direto no app.
>
> ✅ Baixa grátis no Google Play e testa com 10 agendamentos grátis, sem cartão.
>
> [Botão: **Conhecer o app**] →
> https://meustudioemdia.com.br/?utm_source=instagram&utm_medium=manychat&utm_campaign=comente_quero&utm_content=belezaquelucra_duda

**Mensagem 3 (opcional, 24 h depois, só se não clicou):**

> Conseguiu dar uma olhada? Se tiver qualquer dúvida sobre o app, me responde aqui
> que eu te ajudo 💅

## Cuidados

- A Duda é personagem de IA: não dizer na DM "eu uso há X anos" nem dar números
  de resultado.
- O "siga para receber" não pode bloquear para sempre (ver nota da condição).
- Medir pelo UTM `utm_medium=manychat` no site.
