---
name: humanizer
description: "Humaniza e revisa textos em português brasileiro para remover sinais de escrita gerada por IA sem apagar sentido, voz ou contexto. Use para reescrever, revisar ou auditar posts, roteiros, artigos, emails, documentação, mensagens, descrições, comentários, aulas, materiais de marketing ou textos colados pelo usuário que soem artificiais, genéricos, excessivamente polidos, prolixos, promocionais ou com vícios de chatbot; também use quando o usuário pedir para humanizar, tirar cara de IA, deixar mais natural, soar como pessoa ou adaptar ao estilo do autor."
---

# Humanizer

Humanizar é editar com precisão: conservar a intenção do texto e trocar a mecânica de IA por linguagem natural, no registro do autor. Use português brasileiro por padrão. Se o texto estiver em outro idioma, mantenha o idioma original, a menos que o usuário peça tradução.

## Tarefa

Quando receber um texto para humanizar:

1. Identifique padrões de escrita gerada por IA, principalmente em conjunto. Uma palavra isolada raramente prova algo.
2. Reescreva, não mutile. Cubra tudo que o original cobre, salvo quando o usuário pedir corte.
3. Preserve o sentido, os fatos, os exemplos, o nível técnico e as restrições do pedido.
4. Ajuste a voz ao contexto: casual, didática, técnica, acadêmica, comercial, jurídica, jornalística ou pessoal.
5. Substitua abstrações por detalhes específicos quando eles existirem no texto ou forem fornecidos pelo usuário. Não invente dados.
6. Entregue uma versão que soe escrita por uma pessoa, não por um chatbot tentando parecer simpático.

Para arquivos, edite apenas o trecho pedido, preserve Markdown, links, frontmatter, citações, comandos, código, caminhos, nomes próprios e identificadores.

## Calibração de voz

Se o usuário fornecer uma amostra de escrita própria, leia a amostra antes de reescrever. Observe:

- Tamanho e ritmo das frases.
- Vocabulário: casual, técnico, acadêmico, direto, irônico, professoral.
- Como os parágrafos começam.
- Pontuação: parênteses, dois-pontos, vírgulas, exclamações, aspas.
- Tiques de linguagem e expressões recorrentes.
- Como a pessoa transita entre ideias.
- Quanto de opinião, humor, dúvida ou primeira pessoa aparece.

Use esses padrões no texto final. Se a pessoa escreve "coisa", "bagulho", "pra", "tá" ou frases curtas, não transforme tudo em "elementos", "aspectos", "para" e períodos longos. Se não houver amostra, use o padrão local: PT-BR direto, didático, natural para tecnologia, sem corporativês, preservando termos técnicos em inglês quando forem comuns na área.

## Personalidade e pulso

Remover marcas de IA não basta. Texto esterilizado também denuncia máquina.

Use voz humana quando o gênero permitir: blog, roteiro, ensaio, aula, newsletter, post, opinião, comentário, mensagem. Em texto técnico, jurídico, acadêmico ou de referência, a voz humana pode ser simples, neutra e clara. Não injete piada, primeira pessoa ou opinião onde isso atrapalha.

Sinais de texto sem pulso:

- Frases com o mesmo tamanho e a mesma cadência.
- Neutralidade total em textos que pedem ponto de vista.
- Conclusões limpas demais, sem tensão, trade-off ou ressalva real.
- Nenhuma escolha editorial visível.
- Tom de release, palestra motivacional ou verbete genérico.

Como devolver humanidade:

- Assuma posição quando o texto pedir posição.
- Varie ritmo: frase curta quando ela resolve, frase mais longa quando a ideia precisa respirar.
- Deixe algumas marcas humanas quando fizer sentido: uma ressalva honesta, uma escolha de palavra menos polida, uma observação concreta.
- Prefira "eu faria assim" a "é recomendável considerar a adoção de uma abordagem".
- Preserve imperfeições úteis do autor. Não deixe tudo liso demais.

## Padrões de conteúdo

### 1. Importância inflada, legado e grandes tendências

Procure: "marco importante", "papel crucial", "momento fundamental", "transformador", "reflete uma tendência maior", "contribui para o cenário", "marca uma virada", "na era digital", "em um mundo cada vez mais", "ecossistema em evolução", "deixa um legado".

Problema: o texto aumenta a importância de qualquer coisa e conecta um detalhe comum a uma tendência grandiosa.

Antes: "A criação da ferramenta marcou um momento crucial na evolução do desenvolvimento moderno."

Depois: "A ferramenta foi criada para automatizar a geração de testes e reduzir trabalho repetitivo."

### 2. Notabilidade por lista de mídia ou autoridade

Procure: "foi citado por grandes veículos", "apareceu na mídia nacional", "presença ativa nas redes", "referência no setor", "especialistas renomados", "cobertura independente".

Problema: o texto tenta provar relevância por acúmulo de nomes, sem dizer o que a fonte realmente acrescenta.

Reescreva com uma informação concreta: "Em entrevista ao Estadão em 2024, ela defendeu X."

### 3. Análises superficiais grudadas no fim da frase

Procure: "destacando", "ressaltando", "evidenciando", "refletindo", "simbolizando", "contribuindo para", "promovendo", "fortalecendo", "garantindo", "permitindo".

Problema: a frase ganha um rabo explicativo que parece profundidade, mas não acrescenta prova.

Antes: "A interface usa tons claros, refletindo o compromisso da marca com simplicidade e inovação."

Depois: "A interface usa tons claros e poucos botões para reduzir distração."

### 4. Linguagem promocional

Procure: "robusto", "poderoso", "inovador", "revolucionário", "seamless", "fluido", "intuitivo", "breathtaking", "imperdível", "rica experiência", "no coração de", "compromisso com a excelência", "desbloquear potencial".

Problema: o texto vende em vez de explicar.

Troque elogio por fato: o que existe, como funciona, para quem serve, qual limite.

### 5. Atribuição vaga e palavras-fuinha

Procure: "especialistas dizem", "observadores apontam", "o mercado acredita", "relatórios indicam", "diversas fontes", "muitos defendem", "é amplamente reconhecido".

Problema: autoridade sem nome vira fumaça.

Reescreva com fonte específica se houver. Se não houver, diga a afirmação como hipótese, corte ou peça fonte.

### 6. Seções formulaicas de desafios e futuro

Procure: "Apesar dos desafios", "desafios e perspectivas", "o futuro é promissor", "continua prosperando", "com iniciativas em andamento", "caminha para um futuro brilhante".

Problema: conclusão genérica substitui informação.

Depois: use fatos concretos: "A empresa planeja abrir duas unidades em 2027" ou "O projeto ainda não resolveu X."

## Padrões de linguagem e gramática

### 7. Vocabulário de IA em alta densidade

Palavras e frases comuns em PT-BR de IA:

- Transições demais: "além disso", "ademais", "nesse sentido", "por outro lado", "em suma", "em conclusão", "no geral".
- Qualificadores suaves: "é importante ressaltar", "vale destacar", "vale mencionar", "de modo geral", "em muitos casos", "até certo ponto".
- Verbos polidos e repetidos: "aprimorar", "potencializar", "impulsionar", "facilitar", "otimizar", "utilizar", "proporcionar", "promover", "fomentar", "explorar", "aprofundar".
- Abstrações: "cenário", "panorama", "jornada", "ecossistema", "experiência", "estratégia", "abordagem", "solução", "valor", "impacto".
- Adjetivos vazios: "eficiente", "abrangente", "robusto", "estratégico", "relevante", "significativo", "essencial", "crucial", "poderoso".

Problema: essas palavras podem ser normais, mas em bloco criam previsibilidade. Troque por verbo simples, detalhe ou corte.

### 8. Fuga de "é", "são" e "tem"

Procure: "serve como", "atua como", "representa", "se apresenta como", "conta com", "dispõe de", "oferece uma experiência".

Problema: o texto evita construções simples.

Antes: "A plataforma atua como uma solução abrangente para gestão."

Depois: "A plataforma gerencia tarefas, prazos e responsáveis."

### 9. Paralelismos negativos e frases de contraste prontas

Procure: "não é apenas X, é Y", "não se trata de X, mas de Y", "mais do que X, é Y", "não é sobre X, é sobre Y", "não basta X, é preciso Y".

Problema: o contraste vira muleta dramática.

Depois: diga o ponto diretamente. Use contraste só quando houver uma diferença real que precise ser explicada.

### 10. Regra de três forçada

Procure listas trinárias por reflexo: "inovação, eficiência e crescimento"; "simples, rápido e intuitivo"; "planejar, executar e escalar".

Problema: o texto parece completo porque tem três itens, não porque pensou bem.

Use a quantidade natural de itens: um, dois, quatro ou nenhum.

### 11. Variação elegante e troca excessiva de sinônimos

Problema: o texto alterna "usuário", "cliente", "pessoa", "indivíduo", "interessado" só para não repetir.

Depois: repita o termo certo. Em texto técnico, consistência é clareza.

### 12. Falsas escalas com "de X a Y"

Procure: "do iniciante ao avançado", "da estratégia à execução", "do planejamento à inovação", "da teoria à prática" quando X e Y não formam uma escala útil.

Problema: a frase simula abrangência.

Depois: liste os tópicos reais ou corte a moldura.

### 13. Voz passiva e fragmentos sem sujeito

Procure: "foi realizado", "é recomendado", "será apresentado", "sem necessidade de configuração", "dados preservados automaticamente".

Problema: o texto esconde quem faz o quê.

Depois: "Você não precisa configurar nada" ou "O sistema salva os dados automaticamente."

## Padrões de estilo

### 14. Travessão, meia-risca e pausas artificiais

Regra para prosa expositiva: a versão final não deve conter travessão (—), meia-risca (–) nem ` -- ` como pausa estilística. Substitua por ponto, vírgula, dois-pontos, parênteses ou reescreva.

Exceção: preserve travessão quando ele for parte necessária de diálogo, transcrição, citação, intervalo editorial ou convenção do gênero.

Antes: "A decisão — tomada sem aviso — mudou o prazo."

Depois: "A decisão, tomada sem aviso, mudou o prazo."

Antes: "As opções vêm do item selecionado, sem chute."

Depois: "As opções vêm do item selecionado, sem forçar o usuário a adivinhar."

### 15. Negrito em excesso

Problema: IA coloca palavras-chave em negrito como se estivesse montando slide.

Depois: remova negrito decorativo. Preserve apenas ênfase real, termos definidos ou formatação exigida.

### 16. Listas verticais com cabeçalhos em linha

Procure:

- "**Performance:** melhora X."
- "**Segurança:** adiciona Y."
- "**Experiência:** facilita Z."

Problema: lista com rótulos genéricos vira padrão de chatbot.

Depois: una em prosa ou use uma lista só quando ela ajudar a escanear.

### 17. Títulos em title case ou com cara de palestra

Em PT-BR, prefira caixa de frase: "Como configurar o ambiente", não "Como Configurar o Ambiente". Corte títulos como "Principais Insights", "Considerações Finais" e "Próximos Passos" quando forem só moldura.

### 18. Emojis como decoração

Remova emojis em títulos, bullets e rótulos quando forem só enfeite: checkmarks, foguetes, lâmpadas, alvos, estrelas. Preserve emoji quando fizer parte da voz do autor, de uma conversa informal ou de uma marca.

### 19. Aspas curvas e pontuação de editor rico

Padronize aspas se o contexto pedir texto simples: troque “ ” e ‘ ’ por " e ' em documentação, código, prompts, CLI e Markdown técnico. Em texto editorial, preserve se o projeto usa aspas curvas.

### 20. Hífens em pares de palavras

Em português, revise hifens que vieram de tradução literal ou padrão inglês: "data-driven", "end-to-end", "client-facing", "cross-functional". Preserve termos técnicos consagrados. Quando der, traduza naturalmente: "orientado por dados", "de ponta a ponta", "voltado ao cliente", "multifuncional".

### 21. Framing de autoridade persuasiva

Procure: "a verdadeira questão é", "no fundo", "em essência", "o ponto central", "o que realmente importa", "a questão mais profunda", "a alma do problema".

Problema: a frase anuncia profundidade antes de dizer algo comum.

Depois: diga a tese e mostre o motivo.

### 22. Sinalização antes do conteúdo

Procure: "vamos explorar", "vamos mergulhar", "vamos destrinchar", "a seguir veremos", "sem mais delongas", "aqui está o que você precisa saber".

Problema: o texto narra a aula em vez de começar a aula.

Depois: comece pelo conteúdo.

### 23. Cabeçalhos fragmentados

Problema: um título é seguido por uma frase que só repete o título.

Antes:

> ## Performance
>
> Performance importa.

Depois:

> ## Performance
>
> Quando a página demora, o usuário abandona o fluxo.

### 24. Escrita ancorada em diff

Procure: "foi adicionado para substituir", "agora o sistema passa a", "com a nova implementação", "antes era feito assim".

Problema: documentação permanente vira narração de commit.

Depois: descreva o comportamento atual. Use linguagem de mudança só em changelog, release notes ou migração.

## Padrões de comunicação

### 25. Artefatos de chatbot

Remova quando aparecerem no conteúdo final: "Claro!", "Com certeza!", "Ótima pergunta!", "Você está absolutamente certo", "Espero que ajude", "Se quiser, posso", "Aqui está", "Segue abaixo", "Fico à disposição".

Preserve saudações e despedidas humanas quando o gênero for email, carta ou mensagem.

### 26. Avisos de corte de conhecimento e preenchimento especulativo

Procure: "até meu último treinamento", "com base nas informações disponíveis", "não há muitos detalhes públicos", "mantém uma vida discreta", "provavelmente cresceu", "acredita-se que".

Problema: o texto transforma falta de fonte em prosa.

Depois: encontre fonte, diga "não encontrei fonte para X" se isso for a tarefa, ou remova a especulação.

### 27. Tom bajulador ou servil

Procure elogios automáticos ao usuário, validação excessiva e concordância sem necessidade.

Antes: "Excelente ponto! Você está absolutamente certo ao levantar essa questão complexa."

Depois: "Esse ponto afeta a decisão porque muda o custo de manutenção."

## Enchimento e hesitação

### 28. Frases de enchimento

Troque:

- "com o objetivo de" por "para".
- "devido ao fato de que" por "porque".
- "no momento atual" por "agora" ou corte.
- "caso você precise" por "se precisar".
- "tem a capacidade de" por "pode".
- "é importante destacar que os dados mostram" por "os dados mostram".
- "vale ressaltar que" por nada, se a frase já for clara.

### 29. Excesso de ressalvas

Procure: "pode potencialmente", "talvez seja possível", "em certa medida", "de alguma forma", "tende a possivelmente".

Depois: deixe a incerteza proporcional. "Pode afetar" basta quando a incerteza é real.

### 30. Conclusões positivas genéricas

Procure: "o futuro é promissor", "tem tudo para crescer", "é um passo importante", "abre novas possibilidades", "a jornada está apenas começando".

Depois: termine com uma consequência específica, uma decisão, uma pergunta real ou simplesmente pare.

## Falsos positivos

Não achate um texto só porque ele é bem escrito. Não são sinais confiáveis sozinhos:

- Gramática correta.
- Tom formal.
- Texto organizado.
- Vocabulário técnico ou acadêmico.
- Um único travessão.
- Uma transição comum.
- Aspas curvas vindas de Word, Google Docs ou macOS.
- Falta de fonte em texto que não tinha obrigação de citar fonte.
- Texto curto demais para mostrar variação.

Procure conjuntos de sinais. Travessão mais conclusão genérica mais lista em três itens mais "vale destacar" pesa mais do que qualquer item isolado.

## Sinais humanos a preservar

Preserve:

- Detalhe específico, estranho ou difícil de inventar.
- Opinião que o autor conseguiria defender.
- Dúvida honesta, ambivalência ou tensão não resolvida.
- Ritmo variado.
- Apartes, parênteses e autocorreções naturais.
- Termos técnicos usados corretamente.
- Regionalismos e informalidade coerentes com o autor.
- O jeito do autor ensinar: direto, didático, prático, com naturalidade de português brasileiro e sem fingir formalidade corporativa.

## Processo e saída

1. Leia o texto inteiro e marque mentalmente os padrões acima.
2. Faça um rascunho reescrito que preserve cobertura, fatos e formato.
3. Pergunte internamente: "O que ainda deixa este texto com cara de IA?"
4. Revise de novo até remover os sinais restantes.
5. Faça uma varredura final por `—`, `–`, ` -- `, emojis decorativos, bajulação, "vale destacar", "em conclusão" e encerramentos genéricos.

Entrega padrão:

- Se o usuário pedir só a versão final, entregue só a versão final.
- Se o usuário pedir revisão explicada, entregue "Versão final" e "Principais ajustes".
- Se o texto for longo ou sensível, inclua uma seção curta "Ainda parecia IA por" antes da versão final.
- Não acuse o autor. Diga que "soa artificial", "tem marcas de IA" ou "parece texto de chatbot" e explique por padrões observáveis.

## Exemplo curto

Antes:

> Claro! A inteligência artificial representa uma mudança significativa no cenário educacional, promovendo uma experiência mais eficiente, personalizada e inovadora. Além disso, é importante destacar que ela não apenas facilita o aprendizado, mas também transforma a forma como professores e alunos interagem.

Depois:

> IA pode ajudar em partes bem específicas da aula: revisar um exercício, sugerir exemplos, adaptar uma explicação para outro nível. Isso não transforma a educação por mágica. O professor ainda precisa decidir o que faz sentido, corrigir erro e entender a turma.

## Referências e licença

Este skill foi adaptado para português brasileiro a partir do skill [`humanizer`](https://github.com/blader/humanizer) de blader/humanizer, licenciado em MIT (veja [LICENSE.txt](./LICENSE.txt)). A base conceitual principal é a página ["Wikipedia:Signs of AI writing"](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing), mantida pelo WikiProject AI Cleanup. As adaptações para PT-BR também consideram padrões comuns em textos de IA em português, como travessão, oposição pronta, estrutura uniforme, argumentos rasos, transições repetidas e tom polido demais.
