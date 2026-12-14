# Modelo simplificado de Adaptive Padding

## Fundamentação científica

Juarez, M., Imani, M., Perry, M.,
Diaz, C., and Wright, M. (2016).

Toward an Efficient Website Fingerprinting Defense.

ESORICS 2016, LNCS 9878, pp. 27-46.

DOI: 10.1007/978-3-319-45744-4_2

O trabalho apresenta WTF-PAD, uma defesa
probabilística baseada em Adaptive Padding.

## Modelo experimental

A implementação desenvolvida utiliza um limiar
configurável de inatividade.

Os intervalos entre eventos originais que excedem
esse limiar podem receber eventos artificiais.

Os eventos artificiais são distribuídos
uniformemente dentro de cada intervalo selecionado.

Os eventos originais permanecem inalterados.

## Decisões metodológicas

- Modelo determinístico.
- Limiar de inatividade configurável.
- Limite de eventos artificiais por intervalo.
- Limite global de 100000 eventos artificiais.
- Ausência de alterações aos eventos originais.
- Avaliação inicial com séries sintéticas.

## Limitações

Não constitui uma reprodução de WTF-PAD.

Não implementa os histogramas probabilísticos,
as máquinas de estados ou os mecanismos de
controlo descritos no artigo original.

O modelo conhece antecipadamente os limites
dos intervalos, pelo que é exclusivamente offline.

O limite por intervalo pode impedir que todos
os intervalos resultantes sejam inferiores
ao limiar configurado.

A ausência de alteração dos instantes originais
não demonstra ausência de latência numa rede real.

A eficácia da proteção ainda não foi demonstrada.

A referência bibliográfica foi verificada
através do registo institucional da publicação.
