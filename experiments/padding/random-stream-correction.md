# Correcao metodologica dos geradores aleatorios

A avaliacao inicial reutilizava a mesma seed
na geracao dos perfis originais e do Random Padding.

Esta decisao introduzia dependencia entre
os estados iniciais dos geradores pseudoaleatorios.

A avaliacao corrigida utiliza SeedSequence
com componentes especificos para cada perfil,
repeticao e intensidade do Random Padding.

Os perfis originais foram mantidos.

Foram repetidas 810 avaliacoes.

A comparacao automatica verifica:

- Preservacao dos 90 perfis de referencia.
- Preservacao dos 540 resultados deterministas.
- Separacao dos 270 fluxos de Random Padding.
- Comparacao dos 27 grupos experimentais.

Os resultados iniciais foram preservados
para assegurar a rastreabilidade.

A versao corrigida deve ser utilizada
na analise cientifica subsequente.

## Limitacoes

A separacao dos fluxos pseudoaleatorios
nao constitui uma prova de independencia matematica.

A reducao do maior IPAT caracteriza
a alteracao temporal do perfil sintetico.

Nao demonstra protecao do anonimato
nem resistencia a ataques de correlacao.

As intensidades dos diferentes mecanismos
nao correspondem necessariamente ao mesmo overhead.
