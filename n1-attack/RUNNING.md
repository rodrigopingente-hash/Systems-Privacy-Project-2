# Lab 8 — Guia de execução

## Ambiente

Python 3.12.3 e biblioteca padrão Python.

Todos os componentes são executados localmente,
utilizando exclusivamente mensagens e identidades
sintéticas.

Executar os comandos a partir da raiz do repositório,
ativando primeiro o ambiente virtual:

    source ~/systems-privacy/venvs/n1-attack/bin/activate

## Terminal 1 — Mix

    python n1-attack/reference/mix_server.py \
        --host 127.0.0.1 --port 9000 --threshold 5

## Terminal 2 — Servidor de controlo

    python n1-attack/src/control_server.py --port 8080

O servidor implementa HTTP/1.1 e os endpoints
/message, /batch e /health.

O comportamento é neutro: todas as mensagens
válidas consultadas pelo proxy são encaminhadas.

## Terminal 3 — Proxy

    python n1-attack/reference/proxy.py \
        --attack-url http://127.0.0.1:8080 \
        --fail-closed

## Terminal 4 — Receiver

    python n1-attack/reference/receiver.py \
        --name synthetic-recipient --show-all

## Terminal 5 — Cliente

Enviar cinco mensagens sintéticas para atingir
o threshold configurado no mix:

    for i in 1 2 3 4 5; do
        python n1-attack/src/client.py \
            --from "synthetic-sender-$i" \
            --to synthetic-recipient \
            --body "CONTROL-MESSAGE-$i" \
            --port 9001
    done

## Resultado esperado

- Cinco respostas de aceitação do cliente.
- Formação de um batch com cinco mensagens.
- Observação das cinco mensagens no receiver.
- Notificação do batch ao servidor de controlo.

A ordem das mensagens pode variar.

## Evidências existentes

- results/metrics/lab8/integrated-control.json
- results/validation/lab8/integrated-control/
- experiments/lab8/integrated-control.md
- experiments/lab8/anonymity-model.md
- experiments/lab8/anonymity-simulation.md

## Encerramento

Terminar os serviços com Ctrl+C nos respetivos
terminais.

## Limitações

O servidor de controlo não implementa o ataque N-1.

A validação funcional não demonstra isolamento
de uma vítima nem sucesso de um ataque.

O entregável relativo ao servidor de ataque
e a evidência ATTACK RESULT permanecem em falta.
