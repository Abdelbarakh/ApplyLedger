# ApplyLedger

Em desenvolvimento · arquivo

Importe e-mails com Gmail somente leitura ou MBOX, SQLite local e relatórios Excel.

## Problema
Respostas podem se perder entre conversas e contas de e-mail.

## Solução
Classificação por regras e deduplicação geram relatório Excel, sem banco de e-mail na nuvem.

## Verificação
7 testes originais passaram; exportação Excel sintética bem-sucedida. Gmail e Windows não verificados.

## Guia local
Instale dependências e execute a demo sintética, sem e-mails reais.

`python -m pip install -r requirements.txt`

`python tracker.py demo`

## Limitações e próximos passos
Recuperar a revisão local mais nova e validar OAuth, Windows e classificação. Sem alegação de prontidão para produção.
