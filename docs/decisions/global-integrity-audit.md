# Auditoria global de integridade

## Contexto

A auditoria inicial identificou 32 manifestos,
dos quais 26 passaram na verificacao automatica
a partir da raiz do repositorio.

Seis necessitaram de revisao contextual.

## Resolucao

Cinco verificacoes foram realizadas utilizando
os manifestos atuais e os diretorios corretos.

Os manifestos historicos foram preservados.

O manifesto original do Lab 8 corresponde
ao estado dos logs anterior ao encerramento
dos processos.

O manifesto pre-revalidation do Shadow
corresponde ao incidente anterior a recuperacao
dos executaveis.

Estes manifestos nao devem ser interpretados
como representacoes do estado atual.

## Decisoes

Nao foram eliminados objetos Git.

Nao foram alterados manifestos historicos.

Nao foram reinstaladas ferramentas.

Nao foram repetidas experiencias.

## Limitacoes

A verificacao de hashes confirma a consistencia
dos ficheiros relativamente aos registos existentes.

Nao demonstra, por si so, a validade cientifica
das experiencias, a autenticidade da origem
ou a reprodutibilidade numa maquina independente.
