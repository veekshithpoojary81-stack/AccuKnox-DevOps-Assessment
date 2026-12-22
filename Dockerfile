FROM debian:bookworm-slim

RUN apt-get update && \
    apt-get install -y --no-install-recommends \
    bash \
    cowsay \
    fortune-mod \
    fortunes-min \
        socat && \
    rm -rf /var/lib/apt/lists/*

ENV PATH="/usr/games:${PATH}"

RUN useradd --create-home --uid 10001 wisecow

WORKDIR /home/wisecow

COPY --chown=wisecow:wisecow --chmod=755 wisecow.sh .

USER 10001

EXPOSE 4499

CMD ["./wisecow.sh"]