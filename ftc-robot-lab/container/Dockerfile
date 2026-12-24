# The lab's tools at fixed versions. The repository itself is mapped in at /work, not copied.
# Build from ftc-robot-lab/:  docker build -t ftc-robot-lab container
ARG BASE=mcr.microsoft.com/playwright:v1.63.0-noble@sha256:eff16c30e6f3f4af0a03fa4b706120d5e9b0891c344a27d64559aff5900a4a27
FROM ${BASE}

RUN apt-get update \
 && apt-get install -y --no-install-recommends git poppler-utils python3-pip openjdk-21-jdk-headless libgl1 libglu1-mesa \
      prusa-slicer=2.7.2+dfsg-1build2 calculix-ccx=2.21-1 \
 && rm -rf /var/lib/apt/lists/* \
 && pip3 install --break-system-packages --no-cache-dir uv==0.11.32

ENV UV_PYTHON_INSTALL_DIR=/opt/python UV_COMPILE_BYTECODE=1
COPY requirements.txt /tmp/requirements.txt
RUN uv venv --python 3.13.14 /opt/venv \
 && VIRTUAL_ENV=/opt/venv uv pip install --no-cache --require-hashes -r /tmp/requirements.txt

RUN npm install -g opencode-ai@1.19.6 playwright@1.63.0 && npm cache clean --force

COPY --chmod=755 start.sh /usr/local/bin/start-lab
# /config holds OpenCode's logins and sessions. Any user id can run the container.
RUN mkdir -p /config /work && chmod 777 /config \
 && git config --system --add safe.directory /work
ENV HOME=/config PATH=/opt/venv/bin:$PATH NODE_PATH=/usr/lib/node_modules \
    OPENCODE_DISABLE_AUTOUPDATE=1 OPENCODE_ENABLE_EXA=1
WORKDIR /work
EXPOSE 4096
ENTRYPOINT ["start-lab"]
