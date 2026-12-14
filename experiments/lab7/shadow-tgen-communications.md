# Comunicações experimentais TGen

## Resultados

Na execução run-01 da experiência Shadow Tor + TGen,
foram registados:

- 10 eventos de sucesso no cliente direto;
- 10 eventos de sucesso no cliente Tor;
- 20 eventos de sucesso no servidor;
- nenhum evento stream-error nos três registos.

Os eventos do servidor representam a perspetiva
recetora das comunicações e não novas comunicações.

## Reprodutibilidade

O script correlation/scripts/summarize_tgen.py
permite repetir a extração dos resultados.

O resumo JSON inclui os hashes SHA-256 dos
registos originais.

## Limitações

A validação confirma a atividade das aplicações
na rede experimental.

Não demonstra correspondência individual entre
pacotes de diferentes interfaces nem eficácia
de identificação de comunicações.

Os resultados referem-se exclusivamente ao
ambiente sintético e controlado do projeto.
