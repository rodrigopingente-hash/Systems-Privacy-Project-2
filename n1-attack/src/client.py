"""Cliente experimental para mensagens sintéticas locais."""

import argparse
import json
import socket


def build_message(sender, recipient, body):
    if not all(
        isinstance(value, str) and value.strip()
        for value in (sender, recipient, body)
    ):
        raise ValueError("Message fields must be non-empty strings")

    return {
        "type": "send",
        "from": sender,
        "to": recipient,
        "body": body,
    }


def encode_message(message):
    return (json.dumps(message) + "\n").encode("utf-8")


def decode_response(data):
    response = json.loads(data.decode("utf-8"))

    if not isinstance(response, dict):
        raise ValueError("Invalid response")

    if response.get("type") != "ok":
        raise ValueError(f"Message rejected: {response}")

    return response


def send_message(sender, recipient, body, port=9001):
    message = build_message(sender, recipient, body)

    with socket.create_connection(
        ("127.0.0.1", port), timeout=5
    ) as connection:
        connection.sendall(encode_message(message))

        with connection.makefile("rb") as stream:
            response = stream.readline(65537)

        if not response.endswith(b"\n"):
            raise ValueError("Incomplete or oversized response")

        return decode_response(response)


def main():
    parser = argparse.ArgumentParser(
        description="Local synthetic message client"
    )

    parser.add_argument("--from", dest="sender", required=True)
    parser.add_argument("--to", dest="recipient", required=True)
    parser.add_argument("--body", required=True)
    parser.add_argument("--port", type=int, default=9001)

    args = parser.parse_args()

    try:
        response = send_message(
            args.sender,
            args.recipient,
            args.body,
            args.port,
        )
    except (OSError, ValueError) as exc:
        parser.exit(1, f"ERROR: {exc}\n")

    print(json.dumps(response))


if __name__ == "__main__":
    main()
