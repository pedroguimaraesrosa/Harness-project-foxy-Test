# Vértice Mídia · Jardim Musical
# Manual Mestre de Direção Artística

**D02 · v0.1.0 · 15/12/2026 · Proposta para revisão de Pedro**

Este documento orienta a comparação entre alternativas e a preservação do conhecimento. Seu recebimento autoriza zero execuções artísticas. Produção e publicação seguem pausadas. A numeração corresponde às 16 fichas do índice D02.

**Como interpretar** — “Registro” resume decisões ou evidências existentes. “Proposta” indica uma recomendação editorial sujeita a validação. “Em aberto” exige fonte adicional ou decisão. Nenhuma proposta substitui a governança vigente. Os exemplos servem para comparação e não concedem permissão para reproduzir, publicar ou alterar arquivos.

## 01 · Visão estratégica

**Registro.** O primeiro episódio tem a música 007 V3 completa e a procura pela cenoura como fio narrativo. Pedro suspendeu o lançamento para aperfeiçoar a atuação e construir soluções que possam ser testadas em outros personagens.

**Proposta.** Para crianças que ouvem músicas em árabe, cada episódio deve oferecer uma ação que a criança consiga reconhecer, antecipar e acompanhar cantando. Faixa etária específica e território linguístico seguem em aberto. Antes de avaliar uma cena, complete “A criança percebe ___ quando a personagem ___”. Para a descoberta, a criança percebe que Foxy encontrou a cenoura quando o olhar se fixa nela e a mão muda de direção para alcançá-la. Se a flor parecer o prêmio, rever o tempo de atenção dado a ela.

## 02 · Filosofia de produção

**Proposta.** Em caso de conflito, proteger primeiro identidade e sentido da letra, depois legibilidade da ação e dos apoios, ritmo e emoção, por fim acabamento e custo. Uma falha de integridade técnica ou de autorização impede a promoção em qualquer nível.

- Se a mão desaparecer na cauda, ajustar o arco do pulso antes de redesenhar a personagem.
- Se a letra avançar antes de a descoberta ficar clara, encurtar um gesto repetido ou uma distração do cenário. Preservar a gravação aprovada.
- Se o detalhe só melhorar ampliado, comparar novamente no enquadramento do episódio. Se as versões forem indistinguíveis nas condições finais, preferir a mais simples de manter.
- Para testar uma correção de contato, renderizar o trecho afetado com margem antes e depois. Render integral somente no escopo autorizado.

## 03 · Histórico e validade

| Marco | Registro | Limite de uso |
|---|---|---|
| V04 | Corpo V03, mãos A e cauda C em perfil J | As letras só têm sentido dentro desse estudo |
| C4 e C4.1 | C4 recusada após assimetria. Poses XYZ e braços C4.1 aprovados no recorte do índice do estúdio | Simetria é controle para gesto bilateral deliberado |
| C5 a C7.2-B | Aprovações delimitadas e gesto de mão no peito preservado | A leitura “eu?” observada na C7.1 depende da intenção |
| C8.1 | B como base musical de trabalho. Preservar contatos de B e M | Revisão humana do árabe pendente |
| C10.2 | Base operacional com OptiX e CPU de reserva | Fundo em cache experimental |
| C11 e C11.1 | C11 aprovada como base narrativa. Pedro criticou as mãos da C11.1 | Episódio sem aprovação final |
| C12.1 a C12.3.1 | Estudos de pega, oclusão e peso. C12.3 preservada experimentalmente. C12.3.1 controla altura e posição | Não extrapolar resultados da C12.3 para o reteste |
| C13 | Seleção técnica V3 em T03 e T06, V2 nos demais testes | Pausada. T02 e T07 V3 seguem como alternativas de estudo |
| D01 e D01.1 | Coordenação supervisionada, recuperação testada localmente | Sem autorização permanente ou promoção da fila |

**Em aberto.** Conferir o escopo original de cada aceite nas fichas do estúdio antes de lhe dar uso mais amplo. Ausência de uma justificativa deve ficar registrada como lacuna.

## 04 · Identidade visual e direção de cena

**Registro.** A descrição de V04 está em ESTUDIO_ANIMACAO/11_PERSONAGENS/FOXY/Foxy_V01-V04.md, conforme inventário. A mão definitiva permanece aberta.

**Proposta de continuidade baseada nas imagens.** Preservar a silhueta alta com cabeça e tronco integrados, duas orelhas pontudas, olhos ovais e sobrancelhas expressivas. Manter laranja dominante, focinho, barriga e ponta da cauda em creme, extremidades marrons e contorno escuro. A cauda ampla é parte da silhueta. A mão tem um polegar e três dedos. Evitar que o gesto se confunda com o contorno da cauda ou do objeto.

Antes de fixar proporções ou códigos de cor, identificar uma prancha aprovada por Pedro, com versão e hash. Usar a mesma pose, escala e câmera para sobrepor contornos e comparar altura das orelhas, largura do rosto, implantação dos braços, tamanho das mãos e volume da cauda. Não há paleta numérica nem tolerância geométrica definitiva neste manual.

**Enquadramento proposto.** Mostrar pés e sombra quando o apoio for parte da ação. Mostrar objeto, mão e direção dos olhos juntos na descoberta. No detalhe, reservar margem para a copa e para a trajetória completa do punho. Um corte que esconde a perda de contato não resolve a falha.

## 05 · Engenharia de animação

**Registro.** O inventário descreve 52 ossos no rig C13. Consultar C13/Rig/Diagnostico.md antes de concluir o que o rig suporta. Separar parâmetros gerais de tempo e alcance em geral.py das proporções específicas em perfil_foxy.py.

**Proposta.** Admitir compressão breve, redução aparente por perspectiva e desenhos intermediários quando a forma mantém volume e recupera o desenho de repouso. Revisar a estrutura se aparecerem juntas abertas, inversão involuntária do cotovelo, troca súbita de plano ou dedos que mudam de identidade. Comparar o controle, o contorno renderizado e o resultado na câmera final. Se o controle se move e o contorno permanece fixo, investigar a ligação da deformação antes de ajustar o tempo.

Para a pega, acompanhar P, D1, D2 e D3 em uma cópia de diagnóstico. Conferir o resultado sem guias. A palma pode passar atrás do objeto. No fechamento deste plano, o polegar deve se opor aos três dedos agrupados, com curvaturas distinguíveis. Evitar três ovais separados. Aceitar ocultação passageira quando a trajetória explica o desaparecimento e o retorno.

## 06 · Biomecânica e peso

**Proposta de leitura.** Começar pelo apoio. Localizar o pé que suporta a ação, o lado para o qual o quadril se desloca e o instante em que a carga muda de suporte. Depois seguir olhar, ombro, cotovelo e punho. Confirmar que o esforço continua enquanto a personagem carrega o objeto, inclusive na descida.

| Trecho | O que verificar | Intervenção mínima a testar |
|---|---|---|
| C12.3 B F086 e F090 | Tangência da mão livre com a cauda. Em F100 o fundo já reaparece | Afastar o pulso pelo menor arco que esclareça a mão e conferir o cotovelo |
| C12.3 C F049–072 | A demora pode sugerir cenoura presa | Comparar uma variante com compressão gradual do polegar e contrapeso, mantendo a trajetória |
| T04 C12.2.1 F055–058 e F117–119 | A ponta aparecia na parede externa | Reexaminar saída e retorno, incluindo margem F053–060 e F114–125. C12.3 registrou correção no recorte medido |
| C7.1 F196 e F210–215 | Joelhos abertos em “< >” no salto e absorção | Rever a direção da dobra na subida e aterrissagem. Permitir flexão sem impor abertura lateral simétrica |
| C13 T07 | V2 comunica desequilíbrio. V3 melhora absorção e perde clareza | Preservar a perda de equilíbrio de V2 e testar só a recuperação de V3 |

Para diferenciar peso, comparar a mesma altura, objeto, posição de chegada e câmera. Usar a C12.3.1 como ponto de consulta. Avaliar A e B separadamente antes de mostrar a série. Perguntar “O que dificultou levantar?” e registrar se a resposta foi peso, encaixe ou hesitação. Uma inferência de peso não mede massa física.

## 07 · Expressividade emocional

**Proposta para Foxy.** Usar intensidade baixa para transições, média para comunicar a intenção principal e alta no clímax. A intensidade depende da leitura da cena e não corresponde a um valor fixo do rig.

| Intenção | Olhar e rosto | Corpo e ritmo | Sinal de ambiguidade |
|---|---|---|---|
| Curiosidade média | Fixar o alvo e modular uma sobrancelha | Aproximar, sustentar e aguardar resposta | Balanço periódico sugere dança |
| Surpresa breve | Abrir os olhos e arredondar a boca | Interromper o gesto e recuperar | Recuo sustentado e defesa sugerem medo |
| Dúvida | Alternar alvo e interlocutor | Pausa com palma parcialmente aberta | Mão no peito pode significar “eu?” |
| Esforço | Olhar o apoio e reduzir o sorriso | Preparar a transferência e resistir na descida | Só apertar os olhos pode sugerir irritação |
| Alegria alta | Sorrir após reconhecer o objeto | Elevar, estabilizar e compartilhar com o público | Repetir a comemoração dilui o encerramento |

Em T03, perguntar ao crítico o que atraiu a atenção de Foxy. Uma resposta que só descreve balanço merece revisão. No canto, preservar os fechamentos labiais ao intensificar o sorriso.

## 08 · Direção musical árabe

**Registro.** 007 V3 é a gravação de referência do episódio. Preferência de trabalho por voz principal masculina e coro infantil. A base B da C8.1 privilegia intenção musical. O relatório anterior não indicou deriva global. Há observações locais de antecipação e da abertura em مَعًا. Confirmar a letra e o trecho no áudio original antes de editar.

**Proposta de revisão.**

1. Identificar gravação, versão, letra correspondente, idioma ou variedade efetivamente cantada, público e tempo no arquivo. A variedade padrão da série continua em aberto.
2. Ouvir a frase inteira em velocidade normal com imagem. Em trecho ambíguo, usar lenta sincronizada e marcar sílaba, ataque, sustentação e soltura. Separar tempos do trecho curto e do episódio.
3. Conferir fechamento em ب e م quando articulados. Em مَعًا, observar o contato inicial de م e a realização cantada do final separadamente. Não impor fechamento bilabial por uma indicação genérica de nasalidade.
4. Apoiar o gesto principal na palavra relevante. Manter a boca legível nas notas longas e a resposta do coro distinguível da voz principal.
5. Um revisor fluente na variedade escolhida por Pedro registra transcrição ouvida, inteligibilidade, adequação infantil, trecho, parecer e exceções. Sem essa escuta, registrar “linguística pendente”, mesmo com sincronismo técnico correto.

**Lacuna documental.** A ficha 08 do índice recebido tem sinais de interrogação no lugar de caracteres árabes. Recuperar o texto na fonte íntegra e salvar em UTF-8. Não reconstruir palavras perdidas por adivinhação.

## 09 · Avaliação, tolerâncias e desempate

**Proposta para uma revisão autorizada.** Para cada plano, registrar intenção antes do teste em documento separado. Conferir versão, integridade e câmera. Obter uma leitura livre na escala final. Rever contatos em detalhe, comparar as versões na mesma fase do gesto e examinar a transição anterior e posterior. Registrar se houve reprodução humana contínua, sequência de quadros ou amostragem. Identificar o que não foi examinado.

| Resultado | Exemplo | Conduta |
|---|---|---|
| Bloqueio técnico do trecho | Membro desconectado, pé que desliza quando deveria estar plantado, ponta visível pela parede opaca, áudio ou arquivo errado | Marcar quadro e intervalo, preservar base, corrigir em cópia autorizada e repetir teste |
| Revisão artística | A ação pretendida vira outra, o gesto desaparece no cenário, a mão fechada parece perder um dedo | Testar a menor alteração que distingue as leituras |
| Tolerável com evidência | Ocultação coerente ao contornar a raiz, assimetria intencional, variação invisível na escala final | Registrar condição e manter se não afetar continuidade, identidade ou significado |
| Evidência insuficiente | Faltou som, original, revisão linguística, intervalo ou visão de corpo | Deixar o critério pendente e relatar exatamente o que falta |

**Desempate.** Verificar primeiro se as versões respondem à mesma pergunta. B para apresentar e C para comunicar esforço podem coexistir. Em disputa técnica, reproduzir a falha com a mesma entrada. Em disputa artística, solicitar leitura sem rótulos por avaliador sem histórico do teste quando disponível. Se o conflito persistir, enviar a Pedro duas opções com impacto e trecho. Sem nota percentual arbitrária. Parecer favorável não libera publicação.

## 10 · Referências profissionais

**Registro indireto.** O inventário resume um estudo de 176 quadros em 11 sequências de quatro vídeos de Osratouna. Os originais desse estudo não foram revistos na elaboração deste manual.

- R01A 723–729 ajuda a estudar contorno comum de dedos em movimento. Não demonstra pressão sobre uma cenoura.
- R02 mostra apoio dos pés enquanto a cauda desce. Testar a diferença de tempo entre o corpo e a cauda da Foxy.
- R04A 3745–3756 orienta a observação de olhar e suporte. R04B 8436–8445 ajuda a comparar expressão, cabeça e braços. Conferir os identificadores no estudo local antes de reutilizar.

**Proposta.** Registrar fonte, trecho, ação observável e hipótese em campos separados. Aplicar o princípio em uma pose original. Preservar desenho, cenário e encenação próprios do Jardim Musical. Não inferir o software ou a construção interna pela imagem. Manter mídias de terceiros fora do repositório e respeitar as autorizações de uso.

## 11 · Gestão de agentes

**Registro.** O piloto atribuiu coordenação ao Q/A Canal. O mandato foi temporário. D02 cobre organização documental. Em uma etapa futura autorizada, consultar o mandato vigente antes de atribuir tarefas.

| Função | Responsabilidade proposta | Retorno esperado |
|---|---|---|
| Direção | Fixar pergunta, escrever leitura própria antes da crítica e decidir o próximo teste permitido | Parecer com evidência, limite e mudança mínima |
| Integrador | Manter uma cópia de trabalho por variante e um editor por arquivo | Manifesto, dependências, arquivos e hashes |
| Crítico | Receber cópias sem chave e declarar familiaridade prévia | Primeira impressão, quadro, alternativa de leitura |
| Supervisor | Conferir estado, recibo, responsável e duplicidade | Confirmação vinculada à operação, separada da conclusão |

Solicitar crítica independente para mudança de identidade proposta, ação narrativa ambígua, nova habilidade ou candidato à promoção. Uma conferência de integridade pode ser resolvida por evidência técnica. Não atribuir independência adicional a duas leituras do mesmo crítico.

## 12 · Governança e exceções

**Registro.** A D01 teve zero tentativas artísticas. O limite de seis delegações da D01.1 e as cinco rodadas excepcionais da C13 expiraram com os respectivos ensaios. GOVERNANCA_DIRETOR.md descreve, para futuro trabalho autorizado, uma execução, até duas correções justificadas e avaliação final. Consultar a regra vigente e o escopo específico. Este manual não inicia esse ciclo.

**Proposta.** Ao importar cada seção, marcar concordância, novidade, conflito ou ausência de evidência. Preservar a redação anterior e a nova. Registrar responsável, versão, data BRT, trecho, vigência, motivo e condição de reversão. Em conflito, manter a decisão vigente e levar a divergência a Pedro. Se a autoridade for incerta, suspender somente a ação afetada.

## 13 · Segurança e continuidade

**Registro.** Fila e monitoramento desativados. O laboratório D01.1 comprovou recuperação local em dez cenários. A entrega após queda real de ponta a ponta e o isolamento por perfil ainda exigem validação. O leitor de teste restringiu caminhos, mas o processo conseguiu ler fora da pasta. O estado individual de Local scripts nos quatro perfis permanece sem confirmação no relatório.

**Proposta.** Manter desabilitada a aprovação por scripts. Antes de automatizar, verificar permissões efetivas por função com arquivos sintéticos, identificar autor e operação nos recibos, limitar eventos globalmente e testar retomada sem repetir trabalho. Sem prova de conclusão, reconciliar antes de executar de novo. Não usar incidentes simulados como autorização de produção.

Para compartilhar fora do ambiente, Pedro define material, destinatário, finalidade e limite. Excluir segredos, credenciais, conversas privadas, bancos internos e registros vivos. Oferecer ao crítico apenas cópias necessárias. Não introduzir informações pessoais nos registros de decisão.

## 14 · Versionamento e restauração

**Registro.** HARNESS_ATUAL.json seleciona C10_2. STATUS_PRODUCAO.json registra C13 pausada. O lançador requer Harness/gestor.py e Harness/jardim.py, ausentes na biblioteca C13 segundo o índice central. Manter a base atual. A G01 examinou JardimMusical. O repositório separado verticemidia-animacao e sua visibilidade remota não foram verificados nesse recorte.

**Proposta para futura G02 autorizada.**

1. Confirmar a raiz real do repositório separado, que pertence ao projeto correto, e inspecionar alterações existentes sem sobrescrevê-las. Manter o acervo de produção fora da raiz Git.
2. Selecionar explicitamente documentação, código, testes, configurações de exemplo e manifestos revisados. Conferir conteúdo e caminhos antes de incluir. Preservar originais fora do repositório. Não confiar exclusivamente em regras de exclusão.
3. Manter editáveis, gravações e imagens insubstituíveis em cópias independentes. Para cada pacote registrar identificador, versão, tamanho, SHA-256, localização lógica e dependências. CRC íntegro não comprova cobertura nem restauração.
4. Reconstruir em pasta limpa. Conferir hashes, comandos disponíveis, dependências e testes do núcleo. Se falhar, descartar apenas a cópia de ensaio e manter a base anterior. Não modificar o seletor.
5. Pedro autoriza promoção, substituição, reversão de produção e envio externo. Conferir destino e visibilidade privada antes de qualquer envio autorizado. Não há commit ou push nesta entrega.

**Versões propostas.** v0.x indica documento em revisão. Reservar v1.0.0 para a primeira edição explicitamente aprovada. Incrementar a revisão para correções editoriais, a versão secundária para adições compatíveis e a principal quando mudar o sentido de regras aceitas. Registrar o que mudou e a versão anterior.

## 15 · Aprendizados reutilizáveis

**Proposta.** Classificar o registro como observação, hipótese, solução local testada, candidata reutilizável ou padrão aprovado. Para avançar de solução local para candidata, exigir comparação controlada, teste em outro gesto, caso em que a regra falharia e regressão na base anterior. Exigir teste em outra anatomia antes de declarar transferência entre personagens. A promoção exige decisão de Pedro.

**Exemplo.** O contato em B F086 e F090 motiva uma verificação de silhueta em gestos de apresentação. Em outro gesto futuro, verificar se a mão permanece legível quando cruza a cauda. Um toque intencional na cauda é contraexemplo. A regra candidata é conferir intenção e legibilidade. Afastar sempre a mão seria uma generalização indevida.

**Registro mínimo** — identificador, personagem, versão, trecho, observação, hipótese, intervenção, controle, resultado, contraexemplo, regressões, alcance, responsável e decisão.

## 16 · Decisões reservadas a Pedro

**Registro.** Pedro decide identidade, escopo, despesas, ações irreversíveis, publicação e aprovação artística definitiva. O diretor pode recomendar variantes no escopo delegado. Uma preferência do crítico, uma confirmação de entrega e uma aprovação técnica não equivalem à decisão de Pedro.

| Decisão aberta | Recomendação para revisão | Evidência a apresentar |
|---|---|---|
| Identidade e mãos | Preservar a silhueta atual e avaliar a concha articulada como candidata | Prancha identificada, repouso, aceno e pega em escala final |
| Corpo C13 | Conservar a seleção técnica sem promoção | T03, T06 e T07 com alternativas e leitura sem rótulo |
| Voz e público | Definir faixa etária, variedade de árabe e revisor | Letra íntegra e trecho cantado com som |
| Versão do manual | Receber v0.1.0 para confronto com as fichas | Mapa das divergências e fontes |
| Episódio e distribuição | Manter a pausa | Revisão humana contínua, parecer linguístico e decisão específica de publicação |

### Modelo de decisão

- ID, data e responsável —
- Personagem, versão, arquivo e SHA-256 —
- Trecho, FPS e convenção de quadros —
- Pergunta, alternativas e diferença observada —
- Evidência e método de revisão —
- Resultado técnico e limites —
- Parecer artístico experimental —
- Decisão literal de Pedro, fonte e alcance —
- Pendências, validade e reversão —

## Recebimento documental

Preservar o arquivo recebido em D02/Entrada, calcular seu SHA-256 e registrar origem e data. Vincular as seções 01–16 às fichas correspondentes usando o modelo local. Registrar divergências em documento separado. Devolver um resumo das decisões pendentes em ordem de impacto. Não editar fontes, alterar o lançador, ativar rotinas, promover regras nem publicar.

**Fontes consultadas.** INDICE_D02.md, INVENTARIO_CONHECIMENTO_D02.md, GOVERNANCA_DIRETOR.md, INDICE_CENTRAL_HARNESS.md e DIAGNOSTICO_VERSIONAMENTO_G01.md. Complementos do histórico de Pedro, pranchas e pareceres anteriores da Foxy, D01 e D01.1. As 16 fichas individuais e os arquivos de referência citados pelo índice não foram auditados integralmente. O índice D02 e o diagnóstico G01 recebidos apresentam perda de caracteres. Conferir os originais antes de importar trechos corrompidos.
