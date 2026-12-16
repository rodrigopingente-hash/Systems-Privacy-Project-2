# Avaliação estrutural das mensagens artificiais

## Metodologia

Foi realizada uma análise estática da implementação
DefensiveMix, sem modificar o comportamento do sistema.

## Resultado

As mensagens artificiais possuem metadados explícitos,
incluindo o atributo artificial=True.

Consequentemente, a indistinguibilidade ao nível
da representação aplicacional não está garantida.

A possibilidade de observação destes atributos depende
do modelo de ameaça e da visibilidade dos dados.

## Implicações

A implementação demonstra a inserção funcional de
mensagens artificiais e permite medir o seu overhead.

Não demonstra indistinguibilidade criptográfica,
anonimato adicional ou eficácia contra N-1.

## Limitações

A análise estática não substitui uma avaliação
experimental da eficácia de segurança.

## Fonte

n1-defenses/src/defensive_mix.py
