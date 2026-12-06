# Parte 1 · A operação sem depender de você

Varredura de 05/12/2026. Fontes: banco do portal, repositórios, 38 conversas do Claude Code (lidas em parte, ver o fim) e as notas de 8 das 20 reuniões do Granola desde 20/10.

## O diagnóstico em quatro frases

1. **Você executa o trabalho da aluna.** Nas conversas de Madalena, Olímpia, Vanesa e Lu, você fez teleprompter, Miro, CIA e PAP no portal, paleta, calendário, carrosséis, Reels, sites, esteira de produtos e até as mensagens de cobrança. À aluna sobram cinco coisas: gravar, aprovar, responder, atender cliente e criar o link de pagamento.
2. **Nada dispara sozinho.** As 5 rotinas agendadas estão pausadas desde setembro e outubro. A compra no Stripe não gera boas-vindas. O convite de CIA saiu pela última vez em 01/10.
3. **A mesma informação mora em quatro lugares.** Portal, Notion, arquivos locais e WhatsApp. A base de alunas do Notion parou em agosto. O portal tem 5 alunas com atividade, o Notion tem 13 ativas e na call de 25/11 você falou em 19.
4. **O que travou a automação foram decisões suas, não tecnologia.** A lista de novembro parou em quatro perguntas sem resposta.

Dois sinais de preço do problema: o caso Salomé (sistema comercial inteiro por cerca de 500 euros, custo real estimado em 20 mil) e a Olímpia (20 carrosséis, 46 posts, site em dois idiomas, zero venda, saiu achando a entrega pouca).

## Mapa dos processos

| # | Processo | Hoje | Solução | Quem passa a fazer |
|---|---|---|---|---|
| 01 | Compra e boas-vindas | Link do Stripe, nada acontece depois | Stripe avisa o portal, que cria o acesso e manda o e-mail (isso já funcionou 1 vez) | Portal |
| 02 | Onboarding | Você acompanha uma a uma | Sequência de 7 dias com cobrança automática do que falta | Portal |
| 03 | Agendar a CIA | Você cobra | Convite automático no dia 1 do mês e lembrete a cada 5 dias | Portal |
| 04 | Preparar a CIA | Teleprompter e Miro feitos por você | Ficha de 1 página gerada do portal na véspera | Rotina agendada |
| 05 | Depois da CIA | Você escreve CIA e PAP no portal e no Notion | Granola vira rascunho de CIA e PAP no portal. Você só aprova | Rotina + você (10 min) |
| 06 | Liberar atividades | Toda semana, à mão | Libera sozinho quando o gate anterior fecha | Portal |
| 07 | Cobrar aprovação | WhatsApp, à mão | Regra de 48h: lembrete, depois a peça sai da fila | Portal |
| 08 | Check-in | Não acontece | Placar de sexta (5 números) e e-mail de segunda | Portal |
| 09 | Painel das alunas | Você consulta o banco | Resumo de segunda com quem está em risco e a mensagem pronta | Rotina agendada |
| 10 | Pagamento atrasado | À mão | Stripe pausa o acesso e avisa (já existe no portal) | Portal |
| 11 | Renovação e encerramento | 3 alunas paradas em "Oferecer renovação" | Gatilho 4 semanas antes do fim com o relatório de resultado | Portal + você na conversa |
| 12 | Aplicação e triagem | Você responde DM e manda link | Formulário próprio já construído, triagem automática, agenda só para quem passa | Formulário |
| 13 | Antes e depois da call de venda | Briefing e follow-up à mão | Briefing às 8h e rascunho de follow-up às 19h | Rotina agendada |
| 14 | Proposta | Skill existe, uso manual | Proposta gerada da transcrição, você aprova e envia | Skill + você |
| 15 | Captação por e-mail | ManyChat promete um e-mail que não sai | Resend (já ligado) envia o desafio de 6 dias | Resend |
| 16 | Conteúdo seu | 25 Reels por mês, várias rodadas por peça | Lote quinzenal, regras num arquivo só, uma rodada de ajuste | Skills + você grava |
| 17 | Conteúdo das alunas | Feito por você | Deixa de estar incluso. Vira o Time de Marketing que ela opera, ou serviço pago | Aluna ou serviço à parte |
| 18 | Entrega da Essência Digital | Você implementa tudo | Diagnóstico pago, 3 pacotes fechados, pagamento antes | Colaborador que assume a ED |

## Prioridade definida em 06/12

Arrumar tudo antes das 4 alunas de 2027, para elas não passarem pelos problemas de hoje. A ordem das fases segue igual, mas as Fases 1 e 2 e as Fases A, B, C e F da Parte 2 têm que estar prontas antes da primeira entrada.

## Fase 0 · Decisões (esta semana, 2 horas suas)

Sem estas respostas nenhuma fase anda.

01 / **Equipe: respondido em 06/12.** Só a Michelle. Thomas, Sara, Lu e Paulinha não contam como equipe disponível. Consequência: todo processo com dono "Equipe" nos SOPs do portal passa a ser do portal (automático) ou sai do programa. Nada pode depender de uma segunda pessoa.
02 / **Alunas: respondido em 06/12.** 6 ativas: Carina, Madalena, Lu, Vanesa, Rosângela e Thomas. A Olímpia sai. 4 novas entram na primeira semana de janeiro de 2027, que é o prazo de tudo.
03 / **Canal das mensagens automáticas.** Recomendo começar por e-mail e aviso no portal, que já estão ligados. WhatsApp entra depois, com número só do programa.
04 / **Sai sozinha ou passa por você.** Recomendo: lembrete e cobrança saem sozinhos. Tudo que tem opinião sobre o negócio da aluna passa por você.
05 / **Quem assina.** "Equipe Quinta Essência" resolve e não te prende.
06 / **O que está incluso: respondido em 06/12.** Conteúdo feito pela casa só no mês 1, e só carrossel. A partir do mês 2, a aluna instala o Time de Marketing no Claude dela e produz. Ponto em aberto, levantado pela Michelle: o que faz a aluna continuar pagando depois que o time está instalado no Claude dela. Ver "Continuidade" na Parte 2.
07 / **Por que as 5 rotinas foram pausadas.** Se foi ruído ou erro, eu corrijo antes de religar.
08 / **N8N e Evolution.** Estão no ar? Não achei sinal. Se não estão, seguimos sem eles nesta fase.

## Fase 1 · Uma fonte só (semanas 1 e 2)

Meta: o portal vira o único lugar onde mora o estado de cada aluna.

01 / Tirar os dados de exemplo das contas reais. As 12 vendas da Madalena no portal são de exemplo, criadas em 04/12. Enquanto estiverem lá, não dá pra medir nada.
02 / Atualizar a ficha de cada aluna ativa uma vez: início, fim, país, nicho, horas por semana, forma de pagamento.
03 / Congelar o Notion de alunas como arquivo. A partir daqui, CIA e PAP só no portal.
04 / Limpar a trilha: 46 das 144 atividades estão sem bloco nem gate e com três grafias de fase diferentes. Ou entram num bloco ou saem.
05 / Unificar o nome das fases. O portal diz "Respirar e Capitalizar" e a ficha comercial diz "Ativar".
06 / Ligar o cálculo automático dos 16 indicadores do programa. Hoje todos estão vazios.

Pronto quando: você abre uma tela e vê cada aluna com gate atual, dias no programa, último acesso e placar da semana.

## Fase 2 · A jornada da aluna anda sozinha (semanas 2 a 4)

Usa só o que já está ligado: Stripe, portal, Resend com suporte@miluk.com.br, Granola.

01 / Processos 01 e 10: testar a compra de ponta a ponta com um pagamento de teste.
02 / Processo 02: escrever os 7 e-mails de onboarding. Eu escrevo, você aprova uma vez.
03 / Processos 03 e 08: religar o convite de CIA e criar o e-mail de segunda e o placar de sexta.
04 / Processo 07: regra de 48h e o botão "Não quero fazer isto", que já espera o seu ok.
05 / Processo 05: rotina que lê a nota do Granola depois de cada CIA e deixa o rascunho no portal.
06 / Processo 09: religar o painel semanal, agora lendo o portal e não o Notion.
07 / Processo 11: disparar hoje a conversa de renovação de Thomas, Lia e Barbara.

Pronto quando: uma aluna nova entra, faz o onboarding e marca a CIA 1 sem você escrever uma mensagem.

## Fase 3 · Venda do programa (mês 2)

01 / Publicar o formulário de aplicação que já está construído e trocar a chave do Notion que ficou exposta no Typebot.
02 / Ligar o desafio de 6 dias no Resend e corrigir a promessa do ManyChat.
03 / Agendar o briefing das calls e o follow-up do fim do dia.
04 / Fechar uma tabela de preço só. Hoje circulam 2.500 à vista, 6x 480, 6x 499,50, cerca de 2.800 e um preço de indicação.
05 / Medir quatro números: aplicações, calls, propostas, vendas.

## Fase 4 · Conteúdo (mês 2 e 3)

01 / Juntar num arquivo só as regras que você repete em toda conversa (tom, profundidade, "deixa fácil de ler", histórias reais marcadas).
02 / Aplicar as cinco atualizações que estão paradas na conversa "Kelly e Desiree".
03 / Produzir em lote quinzenal: uma sessão de pauta, uma de gravação, uma de aprovação.
04 / Tráfego pago só para evento, não para seguidor. Foi o conselho da call de 25/11 e bate com o resultado de novembro (cerca de 25 libras por 5 seguidores).

## Fase 5 · Essência Digital (até abril)

01 / Diagnóstico pago como porta de entrada. Nada de implementação antes do pagamento.
02 / Três pacotes fechados, tirados do que já foi vendido: sistema comercial com funcionária digital de WhatsApp, painel de gestão, time de marketing.
03 / Propostas abertas hoje: Caroline (escopo no Miro, prometido para a semana de 30/11), Iris e Reinventa (proposta em 3 fases, reunião depois de 09/12), Salomé (decidir se continua).
04 / Passar a operação para o colaborador de confiança antes de abril, com esses três pacotes escritos.
05 / A ideia de plataforma própria fica para depois dessa passagem. Antes disso ela só soma trabalho.

## O que eu não consegui ver

- Li por inteiro poucas conversas. Da maioria, só o trecho final e os resumos.
- Não vi o N8N, a Evolution nem o ManyChat por dentro.
- Não li transcrições de reunião, só as notas.
- Não confirmei quem é a equipe nem quanto tempo cada pessoa tem.
