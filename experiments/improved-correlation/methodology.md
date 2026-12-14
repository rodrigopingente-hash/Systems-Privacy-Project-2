# Avaliação de métricas alternativas de correlação

## Método selecionado

Coeficiente de correlação de Spearman,
implementado através de scipy.stats.spearmanr.

## Fundamentação

Spearman avalia a associação monotónica
através da ordenação relativa dos valores.

## Decisões metodológicas

- Preservação dos algoritmos de referência.
- Mínimo de três observações.
- Rejeição de valores não finitos.
- Rejeição de sequências constantes.
- Rejeição de comprimentos diferentes.
- Avaliação inicial com séries artificiais.

## Incidente durante a validação

A primeira execução dos testes falhou durante
a recolha dos módulos devido à ausência do
diretório correlation/src no caminho de imports.

O log original foi preservado.

Foi adicionada uma configuração pytest.ini
para tornar a resolução dos imports reproduzível,
sem depender de variáveis de ambiente externas.

Os algoritmos originais não foram alterados.

## Limitações

Spearman não resolve diretamente problemas
de desalinhamento temporal ou diferenças
no comprimento das sequências.

Valores repetidos podem limitar a informação
ordinal disponível.

A superioridade experimental relativamente
aos métodos de referência permanece por demonstrar.

## Referência bibliográfica inicial

Spearman, C. (1904).
The Proof and Measurement of Association
between Two Things.
The American Journal of Psychology, 15(1), 72-101.

Referência a verificar antes da versão final
do artigo científico.
