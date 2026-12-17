# G02 | Restauração isolada
1. Compare o SHA-256 do ZIP com o relatório externo. Recuse divergência. Extraia em pasta vazia fora de Git e da produção. Inclua .gitignore.
2. Na pasta Candidato use Python 3.12 ou compatível. Execute python -B verificar.py e espere Integridade OK. O manifesto cobre todos os arquivos exceto ele mesmo. O relatório externo fornece seu hash.
3. Execute python -B lib/teste.py sem otimização. Espere OK. Confira o manual em UTF-8 e os vínculos no índice. Este ensaio não valida Blender, a fila, o áudio ou produção completa.
4. Se falhar, isole a cópia e recomece com o pacote preservado. Nenhum seletor depende deste laboratório. As fontes em FONTES.md são referências históricas, externas ao pacote.
5. Na futura integração autorizada, preservar os finais LF. A normalização Git no Windows pode alterar bytes em um checkout. Conferir atributos e comparar os hashes numa exportação limpa, sem .git ou arquivos administrativos extras. Nunca substituir o .gitignore existente sem conciliar as listas.
