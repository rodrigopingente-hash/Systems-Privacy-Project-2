# Integracao das estrategias de padding em PCAP

Foram aplicados os tres modelos temporais
a uma captura Ethernet sintetica comum.

A captura original contem 150 pacotes,
distribuidos por dez grupos de trafego.

Foram utilizadas as seguintes configuracoes:

- Random Padding: taxa de tres eventos por segundo.
- Constant Padding: tres intervalos por segundo.
- Adaptive Padding: limiar de 0,5 segundos.

A validacao verifica os timestamps,
o conteudo binario dos pacotes,
a multiplicidade dos pacotes originais
e a integridade da captura de referencia.

O overhead em bytes considera os pacotes
serializados, excluindo os cabecalhos
do formato de armazenamento PCAP.

## Limitacoes

As capturas sao inteiramente sinteticas.

Nao existe transmissao de pacotes na rede.

Os pacotes artificiais sao distinguiveis
pelo conteudo utilizado nos testes.

Todos os pacotes possuem o mesmo tamanho.

As configuracoes nao garantem overhead equivalente.

O modelo adaptativo utiliza conhecimento
dos intervalos futuros.

Nao foi demonstrada resistencia a ataques
de correlacao nem melhoria do anonimato.
