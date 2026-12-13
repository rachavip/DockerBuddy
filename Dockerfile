# DockerBuddy 容器版：CLI + compose + buildx 插件齐全，挂载宿主机 docker.sock 即可管理 NAS 上的 Docker
FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# docker 静态 CLI + compose / buildx 插件（版本检测用到 buildx imagetools）
RUN set -eux; \
    apt-get update && apt-get install -y --no-install-recommends curl ca-certificates tzdata && rm -rf /var/lib/apt/lists/*; \
    curl -fsSL https://download.docker.com/linux/static/stable/x86_64/docker-27.3.1.tgz -o /tmp/docker.tgz; \
    tar xzf /tmp/docker.tgz --strip-components=1 -C /usr/local/bin docker/docker; \
    mkdir -p /usr/local/lib/docker/cli-plugins; \
    curl -fsSL https://github.com/docker/compose/releases/download/v2.31.0/docker-compose-linux-x86_64 -o /usr/local/lib/docker/cli-plugins/docker-compose; \
    curl -fsSL https://github.com/docker/buildx/releases/download/v0.17.1/buildx-v0.17.1.linux-amd64 -o /usr/local/lib/docker/cli-plugins/docker-buildx; \
    chmod +x /usr/local/lib/docker/cli-plugins/*; \
    rm -f /tmp/docker.tgz; \
    docker --version && docker compose version && docker buildx version

COPY app.py index.html banner.jpg favicon.png logo.png header-logo.png ./
# 内置代理软件 logo：开箱带全套图标（用户上传的自定义图存 /app/data/logos，持久化）
COPY logos/ /app/logos/

# 配置与图标放 /app/data，compose 里挂出来持久化
ENV TZ=Asia/Shanghai \
    NDM_HOST=0.0.0.0 \
    NDM_PORT=8760 \
    DATA_DIR=/app/data
RUN ln -snf /usr/share/zoneinfo/$TZ /etc/localtime && echo $TZ > /etc/timezone; \
    mkdir -p /app/data

EXPOSE 8760
CMD ["python3", "app.py"]