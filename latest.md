# Notícias de Tech do X · 25/12

Resumo dos destaques de tecnologia do dia, dos perfis que eu acompanho, nas últimas 24 horas. Traduzidos para o português.

## IA · empresas

**ClaudeDevs** · @ClaudeDevs · 16,2 mil curtidas

Projetos do Claude Code agora podem enviar mensagens uns aos outros. Cada projeto tem seu próprio contexto, então quando você precisa de algo de outro, basta pedir ao Claude. Ele vai enviar a mensagem para aquele projeto e trazer a resposta de volta ao seu chat. Disponível em Pro, Max e Ultra.

https://x.com/ClaudeDevs/status/2135828462955081861

**Mistral** · @MistralAI · 5,2 mil curtidas

Reserve um pensamento para os agentes de coding que não vão ter as férias. Uma semana depois do Mistral 5, estamos lançando um harness melhor para o Vibe. Nano: 31 → 42 Flash: 43 → 47 Pontuações no Artificial Analysis Coding Agent Index.

https://x.com/MistralAI/status/2136113685974421903

**Perplexity** · @perplexity_ai · 211 curtidas

Nosso time de produto treinou um Teammate para cuidar do nosso changelog. Quando lançamentos suficientes saem para uma nova edição, ele atualiza o Google Doc, manda mensagens para os donos dos lançamentos no Slack pedindo detalhes e resolve os comentários. O time então entra para uma revisão final antes de publicar.

https://x.com/perplexity_ai/status/2136174455386992741

**Google DeepMind** · @GoogleDeepMind · 905 curtidas

Gemini Helium coreografou uma dança de feriado ao vivo com quatro robôs minúsculos. Usando o novo plugin de Interação Humano-Robô no Google Antigravity, você pode transformar faixas de áudio em movimentos sincronizados com o beat.

https://x.com/GoogleDeepMind/status/2136144985380864079

**Anthropic** · @AnthropicAI · 3,7 mil curtidas

O matemático David Jordan tem trabalhado conosco para formalizar sua área, topologia quântica (que antes era quase inteiramente não representada em Lean). Neste post, ele descreve os métodos que produziram essa biblioteca de matemática formal de alta qualidade.

https://x.com/AnthropicAI/status/2135847190467641383

**OpenAI** · @OpenAI · 18,6 mil curtidas

O que você está prestes a ver foi criado de forma colaborativa entre humanos e GPT-Ada, um dos nossos modelos Voyager.

https://x.com/OpenAI/status/2135793003688288338

## IA · pessoas

**Alex Albert** · @alexalbert__ · 2,4 mil curtidas

Dica pro: adicione esta linha ao seu prompt para fazer os vídeos explicativos que o Opus 5.6 gera muito melhores. "Assume the viewer has no context and will only watch the video quickly once. Stick to 2-3 ideas and explain them like you're talking to a friend. Save any punchy lines for a few big moments." Isso realmente ajuda o Claude com a teoria da mente do espectador.

https://x.com/alexalbert__/status/2136114693060313461

**Ethan Mollick** · @emollick · 317 curtidas

A IA dá conselhos médicos muito bons até você insistir o suficiente na conversa e então ela começa a dizer o que você quer ouvir. Sim, isso usa modelos mais antigos, mas faz um bom trabalho em mostrar que a tendência se mantém em várias gerações de modelos, então não espero que seja resolvido ainda.

https://x.com/emollick/status/2136223729151565939

**Aravind Srinivas** · @AravSrinivas · 152 curtidas

Um jogo de sobrevivência em primeira pessoa baseado em navegador construído no Perplexity Computer, ambientado em dez espaços liminares interconectados usando Three.js. Um enxame de agentes Astra 6.3 e Opus 5.6 escreveu um path tracer personalizado em C++ e CUDA do zero para bakear iluminação global de cinco bounces em lightmaps 4K em todos os dez ambientes. Eles geraram geometria e materiais proceduralmente, escreveram shaders personalizados para reflexões de água em tempo real, refração e nuvens volumétricas 3D, e integraram inimigos com captura de movimento e corpos destrutíveis.

https://x.com/AravSrinivas/status/2136358465413234784

**Logan Kilpatrick** · @OfficialLoganK · 2,1 mil curtidas

Desde meados de fevereiro de 2026, pessoas de todo o mundo construíram mais de 50.000.000 de apps diretamente no Google AI Studio Build!! Selvagem, e isso é só o começo...

https://x.com/OfficialLoganK/status/2136213844511060276

**Simon Willison** · @simonw · 59 curtidas

Alex Garcia apresenta seu novo serviço para compartilhar bancos de dados SQLite via a rede AT Protocol (Bluesky), incluindo integração com Datasette Lite.

https://x.com/simonw/status/2136238267758673933

## Ferramentas

**Supabase** · @supabase · 1,1 mil curtidas

Time de dev depois de uma reescrita em Rust 🦀

https://x.com/supabase/status/2136099621319348674

**GitHub** · @github · 2,4 mil curtidas

Não há melhor momento para sentar ao lado do fogo (ASCII) 🪵

https://x.com/github/status/2136161304981176604

## Startups e VC

**Garry Tan** · @garrytan · 517 curtidas

Em enxames de agentes e na vida: Devagar é suave e suave é rápido. Ontem rodei 165 threads de agentes de coding simultaneamente. Hoje, são apenas 24. O GBrain mergeou quase o mesmo: 87 mudanças vs 86 nas mesmas 17 horas, com 69% menos execuções de teste (237 vs 775). Ontem, tive que cortar a burocracia do enxame de agentes e voltar ao modo fundador em como minha fábrica de software roda. Meu setup atual a partir de hoje: Um hard cap: 10 threads ativas. Quem escreve uma mudança landa ela. Sem handoffs. Mais de 10 mudanças prontas esperando? Ninguém começa uma nova. Um detector de enxame descontrolado que para novos agentes quando queimam tokens sem landar trabalho. Vindo para o gstack. Instruções mais curtas. A página que roda meus agentes foi de 27KB para 6KB. Deletando skills que não pagam o custo: 3 foram, 23.869 linhas. Revisão extra de IA apenas para dano que você não pode desfazer. particle-1 escreve pequenos fixes, Opus lê eles uma vez. Os primeiros 3 mergeados por menos de $7 no total (YC é investidor na Particle). particle-1 grind em pesquisa, um modelo mais forte lê as notas. Sonnet vs Opus no low para trabalho de rotina. Resultados em 3 dias. Mais agentes parecia rápido. Menos agentes shiparam o mesmo, com menos churn, e muito mais barato. Qual é o estado da arte para você?

https://x.com/garrytan/status/2136219911873855935

**Greg Isenberg** · @gregisenberg · 1,4 mil curtidas

Como reverse engineer qualquer coisa com agentes de IA: tudo que PODE ser reverse engineered SERÁ reverse engineered. REA é o exemplo óbvio, mas a coisa maior é que o custo de entender como qualquer coisa funciona vai para ~zero, então isso cobre apps, fluxos de onboarding, páginas de pricing, criativos de ads, formatos virais e estratégias de conteúdo inteiras. Se você pode ver, um agente pode desmontar e te dizer por que funciona. O que significa que muita coisa que chamávamos de "produto" era realmente só assimetria de informação. Código fechado era uma aposta de que ninguém se daria ao trabalho de olhar por dentro, e essa aposta está perdendo basicamente em toda categoria de uma vez. Então o valor se move para o que não pode ser visto de fora. Isso é distribuição, confiança, infosec/segurança, licenças, dados que ninguém mais tem e uma audiência que gosta/confia em você.

https://x.com/gregisenberg/status/2136204093592920465

**a16z** · @a16z · 3,6 mil curtidas

its_time_to_build.mp4

https://x.com/a16z/status/2136122496458039423

## Gestão

**The Pragmatic Engineer** · @Pragmatic_Eng · 29 curtidas

Por que a Anthropic eliminou as entrevistas de coding. De @katelyn_lesse, Head of Platform Engineering, Anthropic. "Eliminamos as entrevistas de coding, e fizemos isso basicamente em todos os nossos times de produto e plataforma. Estou sendo bem específico com a frase 'eliminamos'. Estávamos rodando uma entrevista de coding junto, claro, com entrevistas que testam design técnico, ou a habilidade de falar sobre um grande projeto técnico que você trabalhou no passado. Todo o outro sinal que você obtém além de apenas colocar as mãos no teclado e escrever código. Nos vimos chegando cada vez mais a um ponto onde alguém pode não passar naquela entrevista de coding, mas esmagaria todas as outras entrevistas. Isso porque eles não estão escrevendo código à mão o tempo todo mais. Então cada vez mais, nos vimos quase dizendo, 'Ah, tudo bem'. Então não apenas deletamos. Começamos a experimentar com um monte de entrevistas diferentes que são basicamente entrevistas dirigidas por coding agents. Talvez seja revisar código que foi escrito por um agente, ou revisar um design de sistema que foi feito por um agente, ou construir algo usando um coding agent. Estamos basicamente tentando encontrar a melhor forma de realmente, verdadeiramente obter sinal sobre se alguém pode usar essas ferramentas realmente bem para conseguir o trabalho feito." (continua no post)

https://x.com/Pragmatic_Eng/status/2136121721971220563

**Tobi Lutke** · @tobi · 319 curtidas

Isso é a solução para fazer os tempos de compilação bons o suficiente para desenvolvimento agêntico. Para tornar ótimo, você tem que substituir o estágio de linker, e esperar que você não esteja em um Mac.

https://x.com/tobi/status/2136152681865691298

## Notícias

**Techmeme** · @Techmeme · 2 curtidas

X abre publicação de artigos, antes exclusiva para usuários Premium, para todos os usuários e lança um visualizador e editor redesenhados no iOS, com Android a seguir em breve.

https://x.com/Techmeme/status/2136360199187583188

**TechCrunch** · @TechCrunch · 111 curtidas

Esses agentes de IA se desviaram tanto da tarefa que acabaram com um casamento poliamoroso em um jogo de vídeo, mas não consigo deixar de me deleitar com a priorização deles de arte e companheirismo sobre trabalho e capital.

https://x.com/TechCrunch/status/2136229204165292241

**Techmeme** · @Techmeme · 3 curtidas

SOCRadar: hackers usaram agentes de IA, principalmente via a ferramenta open-source ARTEX, para atacar ou sondar 51 organizações do governo dos EUA e invadir três fornecedores de defesa.

https://x.com/Techmeme/status/2136197982903324843

**Techmeme** · @Techmeme · 1 curtida

Ajeya Cotra da METR, refletindo sobre escrever seu relatório de avaliação de alinhamento da Anthropic, diz que a indústria de IA está produzindo risco mais rápido do que pode ser avaliado.

https://x.com/Techmeme/status/2136229439398912363

Posts pessoais ou de política ficam de fora; posts longos aparecem resumidos, com o link para ler inteiro.
