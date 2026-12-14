# Integracao funcional de Dummy Messages

Foi criada uma extensao da classe ThresholdMix.

A extensao acrescenta mensagens artificiais
antes da operacao original de baralhamento
e distribuicao do batch.

O codigo original permanece inalterado.

O parametro dummy-count permite comparar
o comportamento com e sem mensagens artificiais.

Os testes verificam o tamanho do batch,
a preservacao das mensagens originais,
a unicidade dos identificadores e a
reposicao do estado interno do mix.

## Limitacoes

As mensagens artificiais sao explicitamente
identificaveis nesta implementacao.

Nao foi demonstrada melhoria do anonimato.

Os testes exercitam a logica interna do mix,
nao a comunicacao TCP de ponta a ponta.

A integracao do Heartbeat permanece pendente.

Nao foi avaliada a eficacia contra N-1.
