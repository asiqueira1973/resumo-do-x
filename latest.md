# Notícias de Tech do X · 16/12

Resumo dos destaques de tecnologia do dia, dos perfis que eu acompanho, nas últimas 24 horas. Traduzidos para o português.

## IA · empresas

**ClaudeDevs** · @ClaudeDevs · 11,7 mil curtidas

Você agora pode ter uma conversa por voz com o Claude Code! Aperte o botão de onda sonora e fale o que você quer construir ou mudar. O Claude responde em voz alta e passa para sua sessão. Em beta para planos Pro, Max, Ultra e Team, no desktop e web.

https://x.com/ClaudeDevs/status/2132951643415367772

**Anthropic** · @AnthropicAI · 1,9 mil curtidas

Novo do Anthropic Economic Index: como a IA mudou o trabalho até agora? Nos EUA, a IA parece estar elevando a produtividade. Trabalhadores em indústrias expostas à IA (como software ou bancos) ficaram 20% mais produtivos desde 2022. Em contraste, outras indústrias menos expostas viram apenas 3% de crescimento de produtividade no mesmo período. A IA provavelmente é uma das causas dessa mudança, entre várias.

https://x.com/AnthropicAI/status/2132984863087059173

**OpenAI** · @OpenAI · 3,4 mil curtidas

O GPT-6 Cyber alcançou de forma confiável execução de código em um servidor de teste NGINX sob carga pesada ao adaptar o exploit enquanto rodava. O script original falhou nas mesmas condições. Descrevemos uma nova técnica de exploração chamada dynamic weird machine programming, onde um modelo customiza um exploit para um alvo ao vivo enquanto avalia seu estado de runtime. Isso significa que um atacante pode não precisar mais criar um único exploit que funcione em todas as configurações. Saber com que confiabilidade um bug pode ser explorado em implantações reais ajuda os defensores a decidir o que corrigir primeiro. Usamos uma equação aproximada para estimar o impacto: quão confiável o exploit funciona × quantos sistemas estão expostos × quão importantes esses sistemas são. Se a IA torna os exploits mais rápidos de adaptar, os atacantes podem alcançar mais sistemas mais cedo. Os defensores podem usar as mesmas capacidades para testar quais de seus sistemas estão expostos e priorizar correções.

https://x.com/OpenAI/status/2132963443158511930

**Claude** · @claudeai · 2,5 mil curtidas

Salesforce no Claude está agora geralmente disponível, com novas skills para Marketing, Revenue Cloud e B2B Commerce junto com Sales. Disponível em planos Team e Enterprise.

https://x.com/claudeai/status/2132962348159676551

**ClaudeDevs** · @ClaudeDevs · 6,9 mil curtidas

O modo Broadcast está agora em beta no app desktop do Claude. Ele esconde detalhes sensíveis na tela, como emails, IPs, faturamento, logins recentes e chaves de API, incluindo as coladas no chat. Pode não pegar tudo. Ative em Settings sob Desktop app.

https://x.com/ClaudeDevs/status/2132911536733602047

## IA · pessoas

**Ethan Mollick** · @emollick · 184 curtidas

Interessante: cientistas usando IA reportam economizar em média 8 horas por semana. 2/3 dizem que a IA permite abordar questões de pesquisa que eram impossíveis. Ainda assim, paradoxalmente, mais cientistas dizem que a IA os empurra para pesquisas mais seguras do que arriscadas (provavelmente por disponibilidade de dados).

https://x.com/emollick/status/2133041357723664392

**Demis Hassabis** · @demishassabis · 2,4 mil curtidas

Apresentando Lyria 4 - nosso modelo de música mais avançado até agora! Faixas mais ricas de 48kHz até 5 min. Ferramentas avançadas de edição permitem construir e retrabalhar elementos. Vocais mais expressivos. Traduzir letras entre idiomas. Experimente hoje em Flow Music ou AI Studio.

https://x.com/demishassabis/status/2132914804335772129

**Aravind Srinivas** · @AravSrinivas · 403 curtidas

Passamos de 1T tokens de uso do Astra 6.3 em 100 horas desde o lançamento. 70-30 em termos de split externo vs interno. Continua crescendo em ritmo louco.

https://x.com/AravSrinivas/status/2133084281463619584

**Logan Kilpatrick** · @OfficialLoganK · 9,5 mil curtidas

Apresentando Gemini Decision 2, nosso novo modelo de decisão SOTA, com suporte nativo a imagem, áudio, vídeo, PDF e texto. O Gemini Decision 2 custa $0,10 por 1M tokens de input e $0 para output, com free tier para começar! Tudo com latência e2e de 120-170 ms + janela de contexto de 256K.

https://x.com/OfficialLoganK/status/2132955991616741488

**Simon Willison** · @simonw · 351 curtidas

Espero muito que isso desencadeie uma competição feroz entre OpenAI, Anthropic e Gemini para ver quem consegue otimizar mais agressivamente o tempo de início e a eficiência de memória de seus vários apps de agentes.

https://x.com/simonw/status/2133049126451544567

## Ferramentas

**Amjad Masad** · @amasad · 332 curtidas

A pergunta número um que recebo desde que comecei o Replit: O Replit é construído com Replit? Agora é ainda mais radical: quase todo o trabalho no Replit é feito no Replit. Mega-bootstrapping.

https://x.com/amasad/status/2132897122131612024

**Supabase** · @supabase · 93 curtidas

O plugin do Supabase está no Antigravity Marketplace. Instale e seu agente Antigravity pode construir, consultar e shipar no seu backend Supabase.

https://x.com/supabase/status/2132883741030711729

**Figma** · @figma · 182 curtidas

Consegue adivinhar quantas atualizações tem o agente do Figma (dica: tem 9). Anexe vídeos, salve preferências, marque o agente em comentários e mais.

https://x.com/figma/status/2132915952471982468

**Notion** · @NotionHQ · 385 curtidas

As abas estão agora: mais leves, melhores, mais rápidas, mais fortes. O app desktop do Notion agora usa 20% menos memória em média, com ganhos ainda maiores conforme você abre mais abas. Sem mencionar carregamentos de página mais suaves e uma sidebar que fica no lugar ao trocar de abas.

https://x.com/NotionHQ/status/2132957436105666587

**Databricks** · @databricks · 37 curtidas

Apresentando Issue Detection powered by MLflow. Ele automaticamente encontra issues, propõe fixes e monitora agentes em produção, para que as evals continuem melhorando a qualidade dos agentes. O Issue Detection analisou traces de produção para um AI Shopping Assistant e encontrou duas falhas escondidas: 1. Issue de qualidade: o assistente disse a um shopper que uma caneca em backorder estava pronta para envio. 2. Issue de latência: o assistente rodou três checagens de inventário uma após a outra em vez de em paralelo. Cada issue vem com um fix sugerido e um PR de um clique. Uma vez que o fix ships, você pode monitorar a issue em produção para garantir que não volte.

https://x.com/databricks/status/2132883689658888508

## Produto

**Aakash Gupta** · @aakashgupta · 7 curtidas

Quando você fala com alguém, responde em cerca de 200 milissegundos. Um agente de coding pode precisar de vários minutos para uma tarefa. A Anthropic acabou de lançar uma forma de falar com o Claude Code em voz alta de qualquer maneira, e o bug no próprio demo de lançamento mostra como eles fizeram isso. Esse número 200 vem de um estudo de 2009 que gravou conversas cotidianas em dez idiomas. A média do gap entre turnos ficou na mesma janela estreita em todos. Planejar até uma palavra leva mais de 600 milissegundos ao seu cérebro, então você já está construindo a resposta enquanto a outra pessoa ainda está no meio da frase. É por isso que uma pausa de um segundo em uma ligação parece que algo deu errado. No demo, alguém pede para acelerar uma página de produto. Ele abre page.tsx, depois Reviews.tsx, depois roda um curl para cronometrar quanto tempo a página leva para responder. Três passos antes de saber qualquer coisa útil. Se a voz tivesse que esperar tudo isso antes de falar, você teria silêncio morto toda vez. A Anthropic descreve o fix em uma linha. O Claude responde em voz alta e passa para sua sessão. A fala acontece na velocidade da conversa na caixa de baixo, que lê "Claude is speaking...". O trabalho lento roda na sessão acima e reporta de volta quando termina. O bug que ele encontra é o mesmo problema em miniatura. A página da lâmpada de mesa leva 2,36 segundos para enviar o primeiro byte, porque o servidor espera todos os reviews carregarem antes de mostrar qualquer coisa ao shopper. O Claude diz em voz alta, "Found it! The page is waiting on all the reviews before it shows anything. Want me to load those after?" Coloque a página primeiro e deixe a parte lenta terminar atrás. Essa é a regra que a feature de voz também precisa rodar. A página do demo fez shoppers esperar 2.357 milissegundos, quase 12 vezes mais que o gap que as pessoas deixam entre frases. A mudança maior é quanto você acaba dizendo. Stanford mediu em 2016: pessoas ditavam 153 palavras por minuto versus 52 digitando no telefone. Com um agente de coding as palavras sempre foram o gargalo, porque o agente só sabe o que você se dá ao trabalho de explicar, e quase ninguém digita três parágrafos de contexto quando uma linha parece suficiente. Quando você fala, você divaga, e a divagação é o contexto que o agente estava faltando. Dê um ano e digitar prompts em um agente de coding vai parecer como enviar email para o colega que senta ao seu lado. (continua no post)

https://x.com/aakashgupta/status/2133099055102521384

## Startups e VC

**Pieter Levels** · @levelsio · 355 curtidas

Aqui estão dados do ChartMogul que meu bom amigo Nick Franklin acabou de gerar para mim. O ChartMogul rastreia receita de milhares de empresas SaaS. Crescimento mediano anual de ARR, de dez 2023 até agora por tamanho de ARR: <$300k: 21,6% → 2,0%. $300k–$1M: 29,6% → 9,7%. $1M–$3M: 21,6% → 12,3%. $3M–$8M: 26,1% → 14,7%. $8M–$15M: 23,8% → 21,7%. >$15M: 25,9% → 28,9%. 3 anos atrás toda empresa crescia 20-30% por ano, não importava o tamanho. Agora quanto menor você é, mais lento cresce. Abaixo de $300k ARR, o crescimento caiu 90%. Todo mundo abaixo de $8M ARR perdeu mais de 40% do seu crescimento. Só as maiores empresas SaaS com mais de $15M ARR ainda crescem mais rápido que antes. Labs de AGI estão, como eu esperava, limpando o fundo do mercado.

https://x.com/levelsio/status/2132911055483621612

**Jason Lemkin** · @jasonlk · 19 curtidas

Novo!! SaaS pode estar “morto”. Mas software B2B está pegando fogo. Gasto com software sobe $435B até 2027. Ninguém está cortando orçamentos. Estão movendo eles. Só 7 empresas B2B públicas crescem 30%+. O mercado pune software lento.

https://x.com/jasonlk/status/2133026022236860804

**a16z** · @a16z · 104 curtidas

Ontem, Ari Weinstein da OpenAI lançou o Skydive. Em outubro, ele chamou velocidade o próximo frontier para computer use: "Estamos realmente animados com velocidade. Estamos realmente animados em tornar o computer use superhumano, e animados com coisas que misturam diferentes tipos de interfaces que trazem inputs e outputs multimodais, para que você possa ter experiências mais fluidas com seu computador."

https://x.com/a16z/status/2132970245577154875

## Gestão

**Aaron Levie** · @levie · 139 curtidas

Ponto chave aqui. Literalmente quase tudo que estamos vendo com IA agora ainda é sobre agentes usando as ferramentas que já usamos. E eles ainda são insanamente produtivos. Mas os speed bumps, ineficiências, slowdowns estão lá porque as pessoas só podem fazer coisas serialmente, e os agentes tiveram em grande parte que carregar essas deficiências. As coisas vão começar a ficar selvagens conforme uma nova safra de ferramentas for construída para um mundo onde um agente é o usuário principal ou *único* do serviço. Quando você tem enxames de agentes que usam ferramentas 100X mais rápido (ou em paralelo) comparado a pessoas, tudo vai precisar mudar. Estamos vendo sinais disso em search, finanças, infra, coding, modelagem 3D e outras categorias, mas a lista vai ficar bem mais longa. Cyber, manufatura, life sciences, commerce, ferramentas de knowledge workers e por aí vai. Essencialmente qualquer área onde agentes podem paralelizar trabalho de forma útil, e onde esse throughput de paralelização é desacelerado por fricção em ferramentas que humanos precisavam, será reconstruída para agentes. Pode acontecer lentamente e sutilmente, mas agentes eventualmente vão preferir as ferramentas construídas para eles, e essas vão ficar melhores e melhores até derrubarem as históricas. A internet e o software serão em grande parte construídos primariamente para agentes serem produtivos ao longo do tempo.

https://x.com/levie/status/2133084083085312409

**Gergely Orosz** · @GergelyOrosz · 77 curtidas

Deixe-me traduzir: aumento de 7x na output de PR; enquanto o número total de incidentes CAIU pela metade. É muito impressionante!! Especialmente como a output de PR estava nas alturas durante a semana de Black Friday / Cyber Monday conforme este gráfico. A maioria dos provedores de e-commerce faz freeze de deploy de código nesse tempo.

https://x.com/GergelyOrosz/status/2133117136721580319

**Addy Osmani** · @addyosmani · 1,1 mil curtidas

O que são evals, hill climbing e como o Claude Code pode te ajudar com eles? Uma eval é só uma coleção de amostras de trabalho real e uma definição do que sucesso parece para cada uma. Se você estivesse revisando código, poderia ser 20 exemplos de pull requests que têm bugs conhecidos. Sucesso é só "o revisor encontrou esses bugs?" Sem uma eval, você pode mudar seu prompt um pouco e depois ver como funciona em alguns exemplos e decidir baseado em feeling se a mudança é boa ou não. Com uma eval, você pode ver se a mudança realmente melhorou as coisas, quebrou coisas, e até alinhar todo o time na definição de sucesso (acho que 50% do benefício das evals é só isso). Se você é novo nisso, a eval é o placar e hill climbing é como você melhora. Você faz uma mudança, avalia, mantém se está melhor, reverte se está pior, enxágua e repete. O Claude pode fazer isso por você! Suas evals precisam ser construídas primeiro, já que hill climbing só será tão bom quanto a eval que você tem. E você também vai querer reservar alguns test cases que não usa enquanto faz mudanças. Se você só está melhorando nos exemplos que afinou mas não melhorando em mais nada, então você não está realmente melhorando nada. A parte difícil aqui é geralmente construir uma boa eval. Se você tem um app que usa a Claude API, pode rodar /claude-api build-eval no Claude Code e ele vai construir uma dentro do seu codebase com você. Você checa os exemplos e checa o grading. Depois roda /claude-api hillclimb para melhorar seu app contra ela, uma mudança por vez. Ele mantém alguns exemplos held out, então pode pegar você (ou ele mesmo!) overfitting. Para code review, o comando /eval-builder é uma ótima forma de construir uma eval a partir de bugs reais no codebase que você shipou e depois fixou. Ele vai encontrar os pull requests que introduziram o bug, você confirma que está correto, e depois vai rodar /code-review nesses pull requests e deixar você ver o que a review encontrou, o que não encontrou, e quão barulhenta foi em PRs similares sem bugs conhecidos. Uma vez que você tem isso, tente encontrar um dos bugs que ele não encontrou, escreva uma regra para REVIEW.md para esse tipo de bug, e depois rode a eval de novo para ver se a regra vale a pena.

https://x.com/addyosmani/status/2132929517748642068

## Notícias

**Techmeme** · @Techmeme · 4 curtidas

Manifest, que desenvolve um framework chamado Harbor para medir e melhorar performance de agentes de IA, levantou seed de $60M co-liderado por a16z e Laude Ventures.

https://x.com/Techmeme/status/2133083692658741571

**TechCrunch** · @TechCrunch · 16 curtidas

A Vanta disse que conforme a empresa dobrou o headcount, não viu o crescimento de receita que esperava.

https://x.com/TechCrunch/status/2133092033283637524

**Techmeme** · @Techmeme · 1 curtida

Fontes: desde o crackdown da Anthropic, traders chineses recrutaram intermediários, muitos no Sudeste Asiático, para abrir e revender contas Claude para compradores chineses (Financial Times).

https://x.com/Techmeme/status/2133097526932984079

Posts pessoais ou de política ficam de fora; posts longos aparecem resumidos, com o link para ler inteiro.
