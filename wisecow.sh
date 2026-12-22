#!/usr/bin/env bash

SRVPORT=4499

handle_request() {
    # Read the HTTP request
    IFS= read -r -t 5 request || return 1
    echo "$request" >&2

    # Read remaining HTTP headers
    while IFS= read -r -t 5 header; do
        [[ "$header" == $'\r' || -z "$header" ]] && break
    done

    # Generate cow wisdom
    wisdom=$(fortune | cowsay)
    body="<pre>${wisdom}</pre>"

    # Send HTTP response
    printf 'HTTP/1.1 200 OK\r\n'
    printf 'Content-Type: text/html; charset=UTF-8\r\n'
    printf 'Content-Length: %s\r\n' "$(printf '%s' "$body" | wc -c)"
    printf 'Connection: close\r\n'
    printf '\r\n'
    printf '%s' "$body"
}

if [[ "${1:-}" == "serve" ]]; then
    handle_request
    exit $?
fi

# Verify dependencies
for cmd in fortune cowsay socat; do
    if ! command -v "$cmd" >/dev/null 2>&1; then
        echo "Missing dependency: $cmd"
        exit 1
    fi
done

echo "Wisdom served on port=$SRVPORT..."

# Start concurrent HTTP server
exec socat -T 10 \
    TCP-LISTEN:${SRVPORT},reuseaddr,fork,max-children=20 \
    EXEC:"./wisecow.sh serve"