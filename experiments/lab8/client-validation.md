# Validação do cliente experimental

## Objetivo

Validar o cliente desenvolvido para comunicar
com o Threshold Mix através de JSON sobre TCP.

## Metodologia

Foram realizados testes unitários e um teste
de integração TCP num ambiente local controlado.

O teste de integração utilizou cinco participantes
sintéticos, um destinatário fictício e um
Threshold Mix com threshold igual a cinco.

O servidor foi iniciado automaticamente numa
porta temporária e terminado no final do teste.

## Resultados

- Testes dos componentes originais: 8/8.
- Testes unitários do cliente: 10/10.
- Teste de integração TCP: 1/1.
- Total acumulado: 19/19.
- Mensagens entregues: 5/5.
- Preservação dos conteúdos: 100%.
- Tempo do teste de integração: 0,414 segundos.

## Limitações

O teste valida a comunicação direta com o Mix.

A integração do Proxy e a execução do Receiver
original ainda não foram validadas.

A espera fixa para registo do recetor pode
introduzir instabilidade em ambientes
com elevada carga computacional.

Uma única execução não permite estabelecer
garantias estatísticas de fiabilidade.

O tempo registado corresponde à execução
do teste, não à latência individual das mensagens.

## Evidências

Os testes, logs e manifestos SHA-256 encontram-se
nas pastas n1-attack/tests e results/validation/lab8.
