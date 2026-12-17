# G01 | Diagnóstico local de versionamento
15/12/2026 · Jardim Musical · somente leitura das fontes

**Parecer.** Manter C10.2 intacta. Recomendo testar futuramente o controle de textos e código em cópia isolada, com arquivos criativos em pacotes identificados por SHA-256. Nenhuma migração autorizada ou executada.

Não localizei diagnóstico G01 prévio nem especificação anterior detalhada no histórico e anexos consultados. Escopo adotado conforme a autorização atual. Não houve consulta a servidores, inicialização, alteração do índice Git, commit ou publicação.

## Estado observado
- Git 2.53.0.windows.1 e Git LFS 3.7.1 disponíveis. git rev-parse --show-toplevel falhou por ausência de repositório em JardimMusical. Nenhum .git interno localizado. O repositório vizinho reelmimic não pertence a este recorte. Não há histórico Git local demonstrado para o Jardim. Remotos externos e cópias fora deste recorte não verificados.
- Antes de G01 e D02, 40.508 arquivos somavam 73.302.274.148 bytes em JardimMusical. Só os 35.544 PNG ocupavam 65.547.127.885 bytes. Três arquivos de pelo menos 100 MiB eram ZIPs de D01 e dos testes C7 e C7_2. Soma lógica com cópias e derivados, sem deduplicação.
- C10_2/.gitignore exclui saídas, vídeos MP4, ZIP, logs, arquivos .env e manifesto.json. C10_2/.gitattributes trata blend, wav, png e mp4 como binários, sem filtro LFS declarado ali. Essas regras locais não cobrem o acervo inteiro. Excluir o manifesto sem guardar uma cópia de referência prejudicaria a rastreabilidade.
- HARNESS_ATUAL.json seleciona C10_2. C11 é referência narrativa conforme D01. C12.3 é experimental. C13 pausada tem seleção técnica própria. A versão mais recente não define a base estável.

## Integridade verificada
Leitura e teste CRC integral dos três ZIPs sem erro. SHA-256 do primeiro coincide com D01/Base.sha256. Os demais valores são registros desta leitura. Não houve restauração em produção nem prova de completude do estúdio.

| Caminho relativo | SHA-256 |
|---|---|
| D01/Base.zip | 9992d141cd953ac9ff661eaaf6ea98cfafcdcd9448ea6e5ba82c05435b54b775 |
| D01_1_Backup.zip | ca8dc3a6008720ebaca3edfe5443c9641ea52dce573ec4250092ebbf36245d4a |
| C13/C13_Backup_Selecao.zip | c68c6e3026ac8e557a4721e1e8e4e0749ee55105efb9674836c8a3d7d0cd7588 |

## Plano proposto, pendente de autorização
1. Criar cópia de laboratório fora da árvore estável. Escolher explicitamente scripts, fichas, testes e configurações sem segredos. Excluir bases de mensagens, credenciais, eventos vivos, caches e derivados. Revisar a lista antes de registrar.
2. Separar versões estáveis e experimentos. Um responsável por arquivo. Para cada entrega registrar origem, versão anterior, dependências, decisões, hashes e caminho dos binários. Guardar manifesto revisado em pasta própria. Não misturar aprovação de QA com decisão artística.
3. Preservar originais editáveis, áudio e imagens insubstituíveis em backup independente. Avaliar LFS apenas após definir armazenamento, custo e recuperação. Git sozinho não preserva arquivos ignorados.
4. Antes de promover, reconstruir em pasta limpa, validar hashes e dependências e comparar seletor e resultados com o marco anterior. Se houver divergência, bloquear promoção, manter a base anterior e documentar a falha. Sem aprovação de Pedro para publicação, manter tudo local.
