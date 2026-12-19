# DockerBuddy

<p align="center"><img src="logo.png" alt="DockerBuddy logo" width="420"></p>

NAS Docker 管理助手 —— 一个单文件 Flask 应用 + 单页前端，帮你管理 NAS 上的 Docker Compose 项目：**扫描项目 → 检测镜像新版本 → 一键勾选 → 生成批量升级命令**，内置**镜像测速**帮你实测哪个拉取源最快（自动发现可用加速站），还内置一套面向 Windows 局域网的「代理与加速」配置面板。

## 功能亮点

### 镜像版本检测
- 对每个 Compose 项目的镜像做 **本地 digest 与远端 digest 比对**（`docker image inspect` vs `buildx imagetools inspect`）；
- 浮动 tag（`latest` / `master` / `main` / `beta` / `stable` / `edge` / `dev` / `nightly`）会检测是否有新版；写死版本号的镜像自动标「固定版本」跳过；
- 检测支持直连 / 走代理，失败自动回退另一条路；
- 检测完一键「勾选所有『有新版本』」，**自动跳到升级页**，升级命令即时生成，点「复制命令」即可。

### Docker 项目与升级
- 从 NAS 读取真实的 Compose 项目列表（运行中 / 未运行 / 未部署 / 可升级 / 本地构建）；
- 生成规范的升级命令：每个项目成对执行 `pull` + `up -d`，本地构建项目用 `build --pull`；
- 命令选项：多行·遇错继续 / 单行 `&&` 遇错即停 / 单行 `;` 遇错继续；直连 / 用代理 / 代理失败转直连；可选 `--remove-orphans` 与结束后清理旧镜像；
- docker 拉镜像可走代理（自动读取 Docker 守护进程已有的代理配置）。

### 镜像测速（换源加速）
- 「Docker项目与升级」页顶部有独立的 **⚡ 镜像测速** 面板：粘贴任意镜像名（支持 `mysql:8.0`、compose 里的 `image: xxx` 整行、`ghcr.io/xxx/yyy:tag` 等格式），在 **NAS 上直连实测**——不经过任何代理，测出来的就是 NAS 真实拉取速度；
- 自动按镜像的源配对：Docker Hub 镜像对比官方源 vs 各 Hub 加速站，ghcr.io 镜像对比官方 vs ghcr 加速站；
- **自动发现可用加速站**：内置一批候选镜像站，每次测速先并行探测（镜像能透传获取才算通），通的参与测速对比、挂掉的自动略过——候选站失效不用手动维护；
- **自定义加速源**：把自己知道的镜像站网址填进输入框（空格隔开），测通后会记住，以后每次测速自动带上；
- 结果按速度排序，最快的标 🥇，不通的写明原因（被墙 / 镜像不存在 / 站点拦截），照着结果改 compose 的 `image:` 行即可完成换源；
- Compose 编辑窗内也有「⚡ 测速」按钮，直接测当前编辑的镜像。

### 代理与加速
- 预置主流代理软件清单（面向 Windows 10/11），标注默认端口、协议、是否无界面（内核类）、是否停更（灰底）、节点来源（自带节点 / 需 VPN 账号）；
- 局域网共享指引均来自各软件官方文档 / issue 核实，不用猜；
- 手动添加：可直接选 `.exe` 自动提取图标，支持 SOCKS5 / HTTP / HTTPS 多协议勾选；
- **账号密码按软件分开存储**：切到哪个软件只显示 / 使用哪个软件自己的认证，互不串用；不需要认证的软件输入框自动禁用；
- 「自选 / 全部」滑块：平时只显示你保存的几项，需要时切回全部继续添加。

### 连接设置
- 支持两种后端：部署在 NAS 上直接本机执行（`local`），或跑在 Windows 本机通过 SSH 操作 NAS（`ssh`）；
- 自动识别本机 IP、自动探测代理端口可用性（含认证探测）。

## 环境要求

- Python 3.8+
- Flask、paramiko（SSH 模式需要）
- NAS 上需要 docker / docker compose 命令可用；执行升级命令的用户需在 `docker` 组（无需 sudo）

```bash
pip install flask paramiko
```

## 快速开始

### 方式一：Docker Compose 部署（推荐，NAS 上用这个）

```bash
git clone https://github.com/rachavip/DockerBuddy.git
cd DockerBuddy
cp .env.example .env            # 然后编辑 .env，把 DOCKER_ROOT 改成你的 Compose 项目根目录
docker compose up -d --build
```

打开 `http://<NAS IP>:8760/` 即可使用。

> **`DOCKER_ROOT` 该填什么？** 填你 NAS 上存放 Compose 项目的目录（宿主机路径），容器会原样挂载进去，内外路径一致，升级命令才能直接执行。常见 NAS 的默认位置：
>
> | NAS | 路径 |
> | --- | --- |
> | 飞牛 fnOS | `/vol1/1000/docker`（存储池 1；存储池 2 为 `/vol2/1000/docker`） |
> | 群晖 DSM | `/volume1/docker` |
> | 威联通 QTS | `/share/Container` |
> | unRAID | `/mnt/user/docker` |
> | 通用 Linux | `/opt/docker` |
>
> `docker-compose.yml` 里有两处要改成同一个路径：`environment` 的 `DOCKER_ROOT` 和 `volumes` 的挂载行。
>
> - 你的设置保存在 `data/config.json`，自定义图标在 `data/logos/`，升级版本后 `git pull && docker compose up -d` 即可，配置不会丢；
> - 需要挂载 `/var/run/docker.sock`，容器借此管理宿主机 Docker，请自行评估信任后再部署；
> - 镜像由 GitHub Actions 自动构建推送到 `ghcr.io/rachavip/dockerbuddy:latest`，国内拉不动时可在 compose 里换成注释中的加速源。

### 方式二：直接运行（无 Docker）

```bash
python app.py                  # 本机模式，监听 127.0.0.1:8760
NDM_HOST=0.0.0.0 python app.py # 部署模式，监听 0.0.0.0:8760（局域网可访问）
```

打开 `http://<NAS或本机IP>:8760/`：

1. **连接设置** → 填 NAS 的 IP、SSH 账号密码（部署在 NAS 上时可跳过），点「自动识别地址」；
2. **Docker项目与升级** → 点「扫描 NAS」读取项目列表；
3. **镜像版本检测** → 点「开始检测全部」，看到哪些项目「有新版本」；
4. 点「勾选所有『有新版本』」→ 自动跳到升级页 → 「复制命令」执行。

> 首次运行不需要 config.json，页面里保存设置后会自动生成。

## 目录结构

```
├── app.py          # Flask 后端（单文件）
├── index.html      # 单页前端（单文件）
├── config.json     # 运行时生成的配置（含密码，勿提交）
└── logos/          # 代理软件图标（文件名 = 软件 id，见目录内说明）
```

## 安全说明

- `config.json` 保存 NAS 的 SSH 账号密码与代理认证，**已在 .gitignore 中排除，请勿提交或分享**；
- 服务未做登录鉴权，建议只在局域网内使用，不要直接暴露公网；
- 如需公网访问，请自行加反向代理 + 鉴权。

## 图标说明

`logos/` 目录中的软件图标仅供界面内识别展示，版权归各软件项目所有；你也可以放入自定义软件的 `.exe`（自动提取图标）或任意 png / svg / webp / jpg / gif / ico。

## 许可

本项目采用 **DockerBuddy 自定义许可**（详见 [LICENSE](LICENSE)），要点：

- ✅ **免费使用**：个人 / 家庭 / 组织内部均可免费部署使用，可修改自用；
- ✅ **可以分享**：向他人分发时保留原名称、logo、版本信息与本许可即可；
- ❌ **禁止换皮**：不得移除品牌标识后改名冒充原创；
- ❌ **禁止转售**：未经作者书面授权，不得单独或打包出售。

商业授权请通过 GitHub 仓库联系作者。
