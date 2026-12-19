#!/usr/bin/env python3
'\nDockerBuddy —— NAS Docker 管理助手\n\n两种运行方式，代码自动判别：\n  1. 部署在 NAS 上（推荐）：backend = local，直接本机执行 docker，无需账号密码\n  2. 跑在 Windows 本机：backend = ssh，通过 SSH 登录 NAS 执行\n\n启动：\n  python app.py                         # 本机模式，监听 127.0.0.1:8760\n  NDM_HOST=0.0.0.0 python app.py        # 局域网/部署模式\n'
_BX='%{http_code}'
_BW='/dev/null'
_BV='%s://%s%s:%d'
_BU='--socks5-hostname'
_BT='https://registry-1.docker.io/v2/'
_BS='https://ghcr.io/v2/'
_BR='overrides'
_BQ='只提供本地代理端口，节点/订阅需自己准备'
_BP='https://github.com/bepass-org/oblivion-desktop'
_BO='https://github.com/Juwan-Hwang/Zephyr'
_BN='要密码就配 authentication（用户名:密码），并用 skip-auth-prefixes 放过本机 127.0.0.1/8'
_BM='https://github.com/alonedan/Bettbox'
_BL='shadowquic'
_BK='https://github.com/enfein/mieru'
_BJ='https://github.com/klzgrad/naiveproxy'
_BI='hysteria2'
_BH='clashmeta'
_BG='顶部菜单「程序(Program)」→「允许其他设备连接」'
_BF='SwitchyOmega 是浏览器插件，只影响浏览器自身，系统其他程序用不到'
_BE='Watt Toolkit（Steam++）只加速特定游戏/商店流量，不是通用代理'
_BD='网易 UU 加速器是游戏加速专线，不提供标准 HTTP/SOCKS 代理端口'
_BC='迅游加速器是游戏加速专线，不提供标准 HTTP/SOCKS 代理端口'
_BB='Private Internet Access 客户端走虚拟网卡，不开放标准代理端口'
_BA='/logos/%s.%s?v=%d'
_B9='https://raw.githubusercontent.com/%s/%s/%s'
_B8='^https?://'
_B7='路径不合法（只允许 docker_root 下的 compose 文件）'
_B6='DockerBuddy/'
_B5='User-Agent'
_B4='rootExists'
_B3='favicon.png'
_B2='localhost'
_B1='dockerproxy.net'
_B0='docker.1ms.run'
_A_='registry-1.docker.io'
_Az='^(docker-)?compose\\.(ya?ml)$'
_Ay="sudo -S -p '' bash -c %s"
_Ax='reachable'
_Aw='socks'
_Av='gluetun'
_Au='10808'
_At='#7C3AED'
_As='hiddify'
_Ar='[a-z0-9]+'
_Aq='/repos/'
_Ap='stargazers_count'
_Ao='items'
_An='readme'
_Am='^\\s*image\\s*:\\s*'
_Al='找不到这个项目，请先扫描'
_Ak='no-store'
_Aj='Cache-Control'
_Ai='timeout'
_Ah='latest'
_Ag='running'
_Af='cat %s 2>/dev/null'
_Ae='docker'
_Ad='NDM_PORT'
_Ac='check_total'
_Ab='scan_at'
_Aa='webp'
_AZ='7897'
_AY='logo'
_AX='content'
_AW='hostname'
_AV='direct'
_AU='main'
_AT='/etc/systemd/system/docker.service.d/proxy.conf'
_AS='image'
_AR='restarts'
_AQ='containers'
_AP='images'
_AO='proxyUsed'
_AN='check_done'
_AM='%s.%s'
_AL='ico'
_AK='jpg'
_AJ='png'
_AI='200'
_AH='127.0.0.1'
_AG='7891'
_AF='exact'
_AE='file'
_AD='check_error'
_AC='hint'
_AB='list'
_AA='err'
_A9='full_name'
_A8='code'
_A7='build'
_A6='local'
_A5='checking'
_A4='backend'
_A3='1080'
_A2='7890'
_A1='docker.io'
_A0='installed'
_z='state'
_y='ports'
_x='auth'
_w='none'
_v='verInfo'
_u='ver'
_t='dir'
_s='ignore'
_r='projects'
_q='nasDefault'
_o='custom'
_n='docker_root'
_m='picked'
_l='nas'
_k='https'
_j='user'
_i='path'
_h='password'
_g='POST'
_f='utf-8'
_e='official'
_d='host'
_c='proxy'
_b=':'
_a='txt'
_Z='lanVerified'
_Y='alts'
_X=None
_W='http'
_V='lanHint'
_U='lan'
_T='/'
_S='socks5'
_R='brand'
_Q='lanSteps'
_P='protos'
_O='home'
_N='socks5h'
_M='gh'
_L='#fff'
_K='note'
_J='fg'
_I='bg'
_H='scheme'
_G='port'
_F='error'
_E='name'
_D='id'
_C='ok'
_B=False
_A=True
import os,re,base64,json,time,shutil,socket,threading,subprocess,webbrowser,urllib.request,urllib.error
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor,as_completed
from flask import Flask,request,jsonify,send_from_directory
BASE=Path(__file__).parent
APP_VERSION='1.16'
VERSION_DATE='2026-12-19'
VERSION_NOTES='\n'.join(['项目简介与直达链接：自动识别项目简介、官网和 GitHub 发布页，悬停项目名即可查看，官网和 GitHub 都能一键直达','项目 Logo：优先取仓库自带的 favicon（作者做的小图标），没有则用 README 里的图；也可在备注里直接 Ctrl+V 粘贴图片，上传后即时显示','镜像版本检测页新增「主页」列，可直接打开每个项目的官网 / GitHub','首页项目列表表头加粗居中、双击复制镜像与路径；列宽可拖动自定义，并提供「还原列宽」按钮','端口悬停地址修正为 NAS 的 IP（不再误显示 Windows 本机地址）'])
REPO_URL='https://github.com/rachavip/DockerBuddy'
UPDATE_URLS=['https://raw.githubusercontent.com/rachavip/DockerBuddy/main/VERSION','https://mirror.ghproxy.com/https://raw.githubusercontent.com/rachavip/DockerBuddy/main/VERSION','https://gh-proxy.com/https://raw.githubusercontent.com/rachavip/DockerBuddy/main/VERSION']
DATA_DIR=Path(os.environ.get('DATA_DIR')or str(BASE))
DATA_DIR.mkdir(parents=_A,exist_ok=_A)
CFG_FILE=DATA_DIR/'config.json'
LOGO_DIR=DATA_DIR/'logos'
BUILTIN_LOGO_DIR=BASE/'logos'
app=Flask(__name__,static_folder=_X)
DEFAULT_DOCKER_ROOT=os.environ.get('DOCKER_ROOT','/opt/docker')
DEFAULT_CFG={_l:{_d:'','ip':'',_G:22,_j:'',_h:''},_n:DEFAULT_DOCKER_ROOT,_c:{_H:_N,_d:'',_G:'12338',_j:'',_h:'',_m:'',_o:[],_A0:[],_x:{},_q:_A},'ui':{'orphans':_B,'prune':_B,'mode':'multi','net':_c},_A4:'auto'}
_cfg_lock=threading.Lock()
_state={_r:[],_Ab:_X,_A5:_B,_AN:0,_Ac:0,_AD:'',_AO:''}
def load_cfg():
	A=json.loads(json.dumps(DEFAULT_CFG))
	if CFG_FILE.exists():
		try:
			D=json.loads(CFG_FILE.read_text(encoding=_f))
			for(B,C)in D.items():
				if isinstance(C,dict)and B in A:A[B].update(C)
				else:A[B]=C
		except Exception:0
	return A
def save_cfg(cfg):
	with _cfg_lock:CFG_FILE.write_text(json.dumps(cfg,ensure_ascii=_B,indent=2),encoding=_f)
def shell_quote(s):A="'";return A+s.replace(A,"'\\''")+A
def _which(name):A=shutil.which(name);return A or''
def get_local_ip():
	'取本机在局域网中的 IP（不实际发包）'
	try:A=socket.socket(socket.AF_INET,socket.SOCK_DGRAM);A.connect(('8.8.8.8',80));B=A.getsockname()[0];A.close();return B
	except Exception:return''
SERVER_PORT=int(os.environ.get(_Ad,'8760'))
def detect_backend(cfg):
	'判断该走本机直连还是 SSH。\n\n    auto 模式规则：\n      - 本机有 docker 命令，且 docker_root 目录存在  → local\n      - 否则                                          → ssh\n    强制指定 backend=local / backend=ssh 时直接照办。\n    ';A=(cfg.get(_A4)or'auto').strip().lower()
	if A in(_A6,'ssh'):return A
	B=cfg.get(_n)or''
	if _which(_Ae)and B and os.path.isdir(B):return _A6
	return'ssh'
class LocalRunner:
	'本机直接执行（部署在 NAS 上时使用，无需 SSH 与凭据）'
	def __init__(A,cfg):A.cfg=cfg;A.host=socket.gethostname();A.kind=_A6;A.is_root=hasattr(os,'geteuid')and os.geteuid()==0
	def connect(A):return _A
	def close(A):0
	def run(D,cmd,timeout=60,sudo=_B):
		E=timeout;A=cmd;F=dict(os.environ);F.setdefault('LANG','C.UTF-8')
		if sudo and not D.is_root:
			G=D.cfg.get(_l,{}).get(_h)or''
			if G:A=_Ay%shell_quote(A);B=(G+'\n').encode()
			else:A='sudo -n bash -c %s'%shell_quote(A);B=b''
		else:B=b''
		try:C=subprocess.run(['bash','-lc',A],input=B,capture_output=_A,timeout=E,env=F);return C.stdout.decode(_f,_s),C.stderr.decode(_f,_s),C.returncode
		except subprocess.TimeoutExpired:return'','命令超时（%ds）'%E,124
	def write_file(B,path,content,timeout=30):
		'把 UTF-8 文本写到本机文件（stdin 喂给 cat，避免 shell 转义问题）'
		try:A=subprocess.run(['bash','-lc','cat > %s'%shell_quote(path)],input=content.encode(_f),capture_output=_A,timeout=timeout);return A.returncode,A.stderr.decode(_f,_s)
		except subprocess.TimeoutExpired:return 124,'写入超时'
class SSHRunner:
	'通过 SSH 远程执行（本机运行、管理远程 NAS 时使用）';kind='ssh'
	def __init__(A,cfg):B=cfg;A.cfg=B;A.cli=_X;A._lock=threading.Lock();A.host=(B[_l].get('ip')or B[_l].get(_d)or'').strip()
	def connect(B):
		import paramiko as E;A=B.cfg[_l];C=(A.get('ip')or'').strip()or(A.get(_d)or'').strip()
		if not C:raise RuntimeError('未填写 NAS 地址')
		if not A.get(_j):raise RuntimeError('未填写 NAS 账号')
		B.host=C;D=E.SSHClient();D.set_missing_host_key_policy(E.AutoAddPolicy());D.connect(C,port=int(A.get(_G)or 22),username=A[_j],password=A.get(_h)or'',timeout=12,banner_timeout=12,auth_timeout=12,allow_agent=_B,look_for_keys=_B);B.cli=D;return _A
	def close(A):
		if A.cli:
			try:A.cli.close()
			except Exception:0
			A.cli=_X
	def run(A,cmd,timeout=60,sudo=_B):
		D=timeout
		with A._lock:
			if not A.cli:A.connect()
			if sudo:
				F=A.cfg[_l].get(_h)or'';G=_Ay%shell_quote(cmd);B,C,E=A.cli.exec_command(G,timeout=D)
				try:B.write(F+'\n');B.flush()
				except Exception:0
			else:B,C,E=A.cli.exec_command(cmd,timeout=D)
			H=C.read().decode(_f,_s);I=E.read().decode(_f,_s);J=C.channel.recv_exit_status();return H,I,J
	def write_file(A,path,content,timeout=30):
		'把 UTF-8 文本经 SSH stdin 写到远端文件（run() 不支持自定义 stdin，单独开通道）'
		with A._lock:
			if not A.cli:A.connect()
			B,C,D=A.cli.exec_command('cat > %s'%shell_quote(path),timeout=timeout);B.write(content);B.flush();B.channel.shutdown_write();E=C.channel.recv_exit_status();F=D.read().decode(_f,_s);return E,F
def make_runner(cfg):A=cfg;return LocalRunner(A)if detect_backend(A)==_A6 else SSHRunner(A)
RE_IMAGE=re.compile('^\\s*image:\\s*[\\"\']?([^\\s\\"\'#]+)',re.M)
RE_BUILD=re.compile('^\\s*build\\s*:',re.M)
RE_CTN=re.compile('^\\s*container_name:\\s*[\\"\']?([^\\s\\"\'#]+)',re.M)
RE_RESTART=re.compile('^\\s*restart:\\s*[\\"\']?([^\\s\\"\'#]+)',re.M)
RE_PORTS=re.compile('^\\s*-\\s*[\\"\']?((?:\\d{1,3}(?:\\.\\d{1,3}){3}:)?\\d+(?::\\d+)?(?:/(?:tcp|udp))?(?::\\d+)?)[\\"\']?\\s*$',re.M)
def parse_host_ports(text):
	'从 compose 文本里取宿主机端口（去重、升序）。只认以数字开头的端口映射';C=[];E=_B
	for H in text.splitlines():
		A=H.strip()
		if re.match('^ports\\s*:\\s*$',A):E=_A;continue
		if E:
			if not A or A.startswith('#'):continue
			if not A.startswith('-'):E=_B;continue
			F=A.lstrip('-').strip().strip('"\'');F=F.split(_T)[0];B=F.split(_b)
			if len(B)==1:D=B[0]
			elif len(B)==2:D=B[0]
			else:D=B[-2]
			if D.isdigit():
				G=int(D)
				if 0<G<65536 and G not in C:C.append(G)
	C.sort();return C
def detect_compose_files(nas,root):
	'列出 root 下含 compose 文件的项目目录';G='ls -1 %s 2>/dev/null';B=root;C,H,I=nas.run(G%shell_quote(B),timeout=30)
	if I!=0 and not C.strip():raise RuntimeError('无法读取目录 %s：%s'%(B,H.strip()[:200]))
	J=[A.strip()for A in C.splitlines()if A.strip()];D=[]
	for E in J:
		F=B.rstrip(_T)+_T+E;K,L,L=nas.run(G%shell_quote(F),timeout=15);M=[A.strip()for A in K.splitlines()if A.strip()];A=[A for A in M if re.match(_Az,A,re.I)]
		if not A:continue
		A.sort(key=lambda x:(0 if x.lower()=='docker-compose.yml'else 1,x));D.append({_E:E,_t:F,_AE:A[0],'files':A})
	return D
def read_compose_meta(nas,path):
	'读取 compose 的镜像与构建信息';A,D,B=nas.run(_Af%shell_quote(path),timeout=20)
	if B!=0:return{_AP:[],_A7:_B,_AQ:[],_y:[],_AR:[]}
	C=RE_IMAGE.findall(A);return{_AP:C,_A7:bool(RE_BUILD.search(A)),_AQ:RE_CTN.findall(A),_y:parse_host_ports(A),_AR:RE_RESTART.findall(A)}
def detect_container_states(nas):
	'读所有容器状态与所属 compose 目录';C='{{.Names}}\\t{{.Image}}\\t{{.State}}\\t{{.Label "com.docker.compose.project.working_dir"}}\\t{{.Ports}}';D,E,F=nas.run("docker ps -a --format '%s'"%C,timeout=30)
	if F!=0:raise RuntimeError('docker ps 失败：%s'%E.strip()[:200])
	B=[]
	for G in D.splitlines():
		A=G.split('\t')
		if len(A)<3:continue
		B.append({_E:A[0].strip(),_AS:A[1].strip(),_z:A[2].strip(),_t:A[3].strip()if len(A)>3 else'',_y:parse_published_ports(A[4]if len(A)>4 else'')})
	return B
def parse_published_ports(text):
	"从 docker ps 的 Ports 字段取宿主机端口，例如\n    '0.0.0.0:8760->8760/tcp, :::8760->8760/tcp' → [8760]";B=[]
	for C in text.split(','):
		C=C.strip()
		if'->'not in C:continue
		A=C.split('->')[0].strip()
		if _b in A:A=A.rsplit(_b,1)[1]
		A=A.strip('[]')
		if A.isdigit():
			D=int(A)
			if D not in B:B.append(D)
	B.sort();return B
def scan_all(cfg):
	'完整扫描：目录 → compose → 容器状态';G=cfg;D=make_runner(G)
	try:
		Q=G.get(_n)or DEFAULT_DOCKER_ROOT;R=detect_compose_files(D,Q);S=detect_container_states(D);T=(G.get('ui')or{}).get('nameOverrides')or{};H={};J={}
		for B in S:
			F=B[_t]
			if not F:continue
			K=H.get(F);L={_Ag:0,'restarting':1,'created':2,'exited':3,'paused':4}
			if K is _X or L.get(B[_z],9)<L.get(K,9):H[F]=B[_z]
			if B[_z]==_Ag and B.get(_y):
				M=J.setdefault(F,[])
				for N in B[_y]:
					if N not in M:M.append(N)
		O=[]
		for A in R:
			E=read_compose_meta(D,A[_t]+_T+A[_AE]);C=E[_AP];U=H.get(A[_t],'absent');V=sorted(J.get(A[_t],[]));P=0
			for W in C:
				try:
					X,Y,Y=D.run("docker image inspect --format '{{.Size}}' %s 2>/dev/null"%shell_quote(W),timeout=15);I=(X or'').strip().splitlines()
					if I and I[0].strip().isdigit():P+=int(I[0].strip())
				except Exception:0
			O.append({_E:T.get(A[_t]+_T+A[_AE])or A[_E],_i:A[_t]+_T+A[_AE],_t:A[_t],_AE:A[_AE],'img':C[0]if C else'','imgCount':len(C),_AP:C,'hosts':sorted(set(image_host(A)for A in C)),_AR:sorted(set(E.get(_AR,[]))),_A7:E[_A7],_AQ:E[_AQ],_y:V,'declaredPorts':E.get(_y,[]),'size':P,_z:U,_u:'unknown',_v:''})
		return O
	finally:D.close()
def read_docker_proxy(nas):
	'从 docker info 读出守护进程当前代理，返回 (proxy_url, no_proxy)。\n\n    docker info 里 URL 常被脱敏成 xxxxx:xxxxx，所以优先读 systemd drop-in 原文。\n    ';I='no proxy';C,D='',''
	for J in(_AT,'/etc/systemd/system/docker.service.d/http-proxy.conf'):
		E,H,K=nas.run(_Af%shell_quote(J),timeout=10)
		if K==0 and E.strip():
			for F in E.splitlines():
				L=F.strip();G=re.match('Environment\\s*=\\s*"?([A-Za-z_]+)=([^"]*)"?',L)
				if not G:continue
				B,A=G.group(1),G.group(2).strip()
				if B in('HTTPS_PROXY','https_proxy','HTTP_PROXY','http_proxy')and not C:C=A
				elif B in('NO_PROXY','no_proxy')and not D:D=A
			if C:return C,D
	E,H,H=nas.run("docker info 2>/dev/null | grep -iE 'HTTPS Proxy|HTTP Proxy|No Proxy'",timeout=20)
	for F in E.splitlines():
		if _b not in F:continue
		B,A=F.split(_b,1);B,A=B.strip().lower(),A.strip()
		if A and'xxxxx'in A:continue
		if _c in B and I not in B and not C:C=A
		elif I in B and not D:D=A
	return C,D
PROXY_REQUIRED_HOSTS=_A1,_A_,'index.docker.io','auth.docker.io','quay.io','registry.k8s.io','ghcr.io/x','mcr.microsoft.com','nvcr.io','registry.gitlab.com'
DIRECT_PREFERRED_HOSTS='ghcr.io',_B0,_B1
def image_host(img):
	'从镜像名取仓库域名；无域名视为 Docker Hub'
	if _T not in img:return _A1
	A=img.split(_T,1)[0]
	if'.'in A or _b in A or A==_B2:return A
	return _A1
def _probe_digest(nas,img,env_prefix,timeout=30):
	'跑一次 buildx imagetools，返回顶层 digest（失败返回空串）';A=timeout;C,D,D=nas.run('%stimeout %d docker buildx imagetools inspect %s 2>&1'%(env_prefix,max(A-5,10),shell_quote(img)),timeout=A)
	for E in C.splitlines():
		B=E.strip()
		if B.startswith('Digest:'):return B.split(_b,1)[1].strip()
	return''
def check_versions(cfg,projects):
	'逐项检测镜像版本：本地 digest vs 远端 digest\n\n    代理策略（对每个镜像独立决策，并在失败时自动回退）：\n      - Docker Hub / quay / mcr 等：先走代理，失败则直连再试\n      - ghcr.io 等：先直连（实测更快），失败则走代理再试\n    ';H=projects;B=make_runner(cfg);D=cfg.get(_c)or{};N=D.get(_H)or _N;O=D.get(_x)or{};E=O.get(D.get(_m)or'')or{};I=''
	if E.get(_j):J=E.get(_h)or E.get('pass')or'';I=E[_j]+(_b+J if J else'')+'@'
	K=D.get(_d)or'';L=str(D.get(_G)or'');A='%s://%s%s:%s'%(N,I,K,L)if K and L else'';_state[_A5]=_A;_state[_Ac]=len(H);_state[_AN]=0;_state[_AD]=''
	try:
		B.connect()
		if not A:
			F,U=read_docker_proxy(B)
			if F and'xxxxx'not in F:A=F
		_state[_AO]=A;M='HTTPS_PROXY=%s HTTP_PROXY=%s '%(shell_quote(A),shell_quote(A))if A else'';G='';P=threading.Lock()
		def C():
			with P:_state[_AN]+=1
		def Q(p):
			'检测单个项目，异常不影响其他项目';O='nolocal';N='fixed'
			try:
				D=p.get('img')or''
				if not D or p.get(_A7):p[_u]=N if p.get(_A7)else O;p[_v]='本地构建'if p.get(_A7)else'无镜像名';return C()
				I=D.rsplit(_b,1)[-1]if _b in D.rsplit(_T,1)[-1]else''
				if I.lower()not in(_Ah,'master',_AU,'beta','stable','edge','dev','nightly'):p[_u]=N;p[_v]=I or'无 tag';return C()
				J,P,P=B.run("docker image inspect --format '{{index .RepoDigests 0}}' %s 2>/dev/null"%shell_quote(D),timeout=20);E=''
				if'@'in J:E=J.strip().split('@',1)[1].strip()
				if not E:p[_u]=O;p[_v]='本地未拉取';return C()
				Q=image_host(D)
				if Q in DIRECT_PREFERRED_HOSTS or not A:
					H=[(_AV,G)]
					if A:H.append((_c,M))
				else:H=[(_c,M),(_AV,G)]if A else[(_AV,G)]
				F,K='',''
				for(L,R)in H:
					if L==_c and not A:continue
					F=_probe_digest(B,D,R,timeout=28)
					if F:K=L;break
				if not F:p[_u]=_Ai;p[_v]='直连/代理均不通'if A else'查询失败';return C()
				p['via']=K
				if F==E:p[_u]='current';p[_v]=E[:19]
				else:p[_u]='outdated';p[_v]=E[:12]+' → '+F[:12]
				return C()
			except Exception as S:p[_u]=_Ai;p[_v]='异常：'+str(S)[:40];return C()
		R=6 if getattr(B,'kind','')==_A6 else 2
		with ThreadPoolExecutor(max_workers=R)as S:list(S.map(Q,H))
		return _A
	except Exception as T:_state[_AD]=str(T);raise
	finally:_state[_A5]=_B;B.close()
@app.route(_T)
def index():A=send_from_directory(str(BASE),'index.html');A.headers[_Aj]=_Ak;return A
def _seed_builtin_logos():
	'首次启动：把内置 logo 铺进用户 logos 目录（只铺缺的，不覆盖已上传的）。\n\n    用户上传/替换的图永远以用户目录为准；内置图只是保证新部署开箱就有全套图标。\n    '
	try:
		if not BUILTIN_LOGO_DIR.is_dir():return
		LOGO_DIR.mkdir(parents=_A,exist_ok=_A)
		for A in BUILTIN_LOGO_DIR.iterdir():
			if not A.is_file()or A.name.startswith('README'):continue
			B=LOGO_DIR/A.name
			if not B.exists():B.write_bytes(A.read_bytes())
	except Exception:0
_seed_builtin_logos()
@app.route('/logos/<path:fn>')
def logo_file(fn):
	'代理软件 logo：优先用户 logos/ 目录（可上传替换），没有再回退内置 logos/。\n\n    URL 带 ?v=mtime 版本号，替换即刻生效、不吃浏览器旧缓存。\n    ';A=LOGO_DIR/fn
	if not A.is_file():A=BUILTIN_LOGO_DIR/fn
	if not A.is_file():return'',404
	B=send_from_directory(str(A.parent),A.name,max_age=0);B.headers[_Aj]=_Ak;return B
@app.route('/favicon.png')
def favicon_file():'站点图标：DockerBuddy 品牌图（裁剪版）';return send_from_directory(str(BASE),_B3,max_age=3600)
@app.route('/logo.png')
def brand_logo():'品牌完整 logo（含文字），README / GitHub 头像同源';return send_from_directory(str(BASE),'logo.png',max_age=3600)
@app.route('/banner.jpg')
def banner_file():'页面顶部条幅背景图（no-cache：换图刷新即生效，不占缓存）';A=send_from_directory(str(BASE),'banner.jpg',max_age=0);A.headers[_Aj]=_Ak;return A
@app.route('/header-logo.png')
def header_logo():'页头标题旁的 logo（用户提供的小图，256x256）';return send_from_directory(str(BASE),'header-logo.png',max_age=3600)
@app.route('/api/config',methods=['GET',_g])
def api_config():
	H='hasPassword'
	if request.method=='GET':A=load_cfg();B=json.loads(json.dumps(A));B['version']=APP_VERSION;B['version_note']=VERSION_NOTES;B['version_date']=VERSION_DATE;B['repo_url']=REPO_URL;B[_l][H]=bool(A[_l].get(_h));B[_c][H]=bool(A[_c].get(_h));B[_c][_x]=A[_c].get(_x)or{};B[_l][_h]='';B[_c][_h]=A[_c].get(_h)or'';G=detect_backend(A);B['runtime']={_A4:G,'kind':'本机直连（已部署在 NAS）'if G==_A6 else'SSH 远程连接',_AW:socket.gethostname(),'localIp':get_local_ip(),'serverPort':SERVER_PORT,'needCredentials':G=='ssh','dockerFound':bool(_which(_Ae)),_B4:os.path.isdir(A.get(_n)or'')};return jsonify(B)
	E=request.get_json(force=_A)or{};A=load_cfg();I={_c:(_d,_G,_j),_l:(_d,'ip',_j),_n:('',)}
	for C in(_l,_c,'ui',_n,_A4):
		if C not in E:continue
		if isinstance(E[C],dict):
			J=I.get(C,())
			for(F,D)in E[C].items():
				if F in(H,):continue
				if F==_h and D=='':continue
				if F in J and isinstance(D,str)and D.strip()=='':continue
				A[C][F]=D
		else:
			D=E[C]
			if C==_n and isinstance(D,str)and D.strip()=='':continue
			A[C]=D
	save_cfg(A);return jsonify({_C:_A})
@app.route('/api/version/check')
def api_version_check():
	'页头版本徽标点击检测：从 GitHub 更新源拉取最新版本号比对。'
	def B(s):
		try:return tuple(int(A)for A in s.strip().split('.'))
		except Exception:return()
	try:
		import urllib.request;A='';C=''
		for D in UPDATE_URLS:
			try:
				E=urllib.request.Request(D,headers={_B5:_B6+APP_VERSION})
				with urllib.request.urlopen(E,timeout=8)as F:A=F.read().decode(_f,_s).strip()
				if A and B(A)!=():break
			except Exception as G:C=str(G)
		if not A or B(A)==():raise ValueError(C or'所有更新源均不可达')
		return jsonify({_C:_A,_Ah:A,'up_to_date':B(A)<=B(APP_VERSION)})
	except Exception as H:return jsonify({_C:_B,_F:str(H)})
@app.route('/api/detect')
def api_detect():
	'自动识别本机 / NAS 地址与执行后端';H='flyos';D='nasIp';C='nasHost';E=load_cfg();F=detect_backend(E);A={'localIp':get_local_ip(),C:'',D:'',_AW:'',_A4:F}
	if F==_A6:A[C]=socket.gethostname();A[D]='';A[_AW]=socket.gethostname();A[_K]='服务已部署在 NAS 本机，直接本地执行 docker；NAS IP 无需填写';return jsonify(A)
	B=(E[_l].get(_d)or H).strip();A[C]=B
	for G in[B,B+'.local',H]:
		try:A[D]=socket.gethostbyname(G);A[_AW]=G;break
		except Exception:continue
	return jsonify(A)
@app.route('/api/test')
def api_test():
	'测试执行通道与 docker 可用性';C=load_cfg();A=make_runner(C)
	try:D=time.time();A.connect();E=int((time.time()-D)*1000);N,B,F=A.run('docker ps -q 2>&1 | head -1',timeout=20);G=F==0;H,B,B=A.run('docker compose version --short 2>/dev/null',timeout=15);I,B,B=A.run('id -nG 2>/dev/null || id -Gn',timeout=10);J=_Ae in I.split();K,B,B=A.run('ls -d %s 2>/dev/null'%shell_quote(C.get(_n)),timeout=15);L=bool(K.strip());return jsonify({_C:_A,'connMs':E,_A4:A.kind,'dockerOk':G,'composeVersion':H.strip(),'inDockerGroup':J,_B4:L,'root':C.get(_n)})
	except Exception as M:return jsonify({_C:_B,_F:str(M)}),200
	finally:A.close()
@app.route('/api/project/up',methods=[_g])
def api_project_up():
	'启动 / 停止单个项目（对应 docker compose up -d 与 stop）\n\n    只认扫描结果里出现过的 compose 文件路径，不接受任意路径，\n    避免这个接口变成「执行任意 docker compose」的后门。\n    ';S='raw';R='permission denied';Q='stop';P='action';J='up';K=request.get_json(force=_A,silent=_A)or{};L=(K.get(_i)or'').strip();D=(K.get(P)or J).strip()
	if D not in(J,Q):return jsonify({_C:_B,_F:'action 只能是 up 或 stop'}),200
	E={A[_i]for A in _state[_r]}
	if not E:
		T=load_cfg()
		try:
			for U in scan_all(T):E.add(U[_i])
		except Exception as F:return jsonify({_C:_B,_F:'扫描失败：%s'%F}),200
	if L not in E:return jsonify({_C:_B,_F:_Al}),200
	V=load_cfg();G=make_runner(V)
	try:
		M='docker compose -f %s %s'%(shell_quote(L),'up -d'if D==J else Q);N,H,I=G.run(M,timeout=600)
		if I!=0 and R in(H or'').lower():N,H,I=G.run(M,timeout=600,sudo=_A)
		C=(N or'')+(H or'')
		if I!=0:
			A=C.lower()
			if R in A:B='没有操作 docker 的权限，检查 NAS 账号是否在 docker 组'
			elif'no such file'in A:B='compose 文件不见了，可能已被删除或改名'
			elif _Ai in A or'timed out'in A:B='拉取镜像超时，检查代理是否可用'
			elif'no configuration file provided'in A:B='compose 文件读不到，检查文件是否还在'
			else:O=[A for A in C.strip().splitlines()if A.strip()];B=O[-1][:200]if O else'执行失败'
			return jsonify({_C:_B,_F:B,S:C[-800:]}),200
		return jsonify({_C:_A,P:D,S:C[-800:]})
	except Exception as F:return jsonify({_C:_B,_F:str(F)}),200
	finally:G.close()
def _compose_path_allowed(cfg,path):
	A=path;B=(cfg.get(_n)or DEFAULT_DOCKER_ROOT).rstrip(_T);A=(A or'').strip()
	if not A.startswith(B+_T):return _B
	C=A.rsplit(_T,1)[-1].lower();return bool(re.match(_Az,C))
@app.route('/api/compose/read')
def api_compose_read():
	C=load_cfg();A=(request.args.get(_i)or'').strip();E={A[_i]for A in _state[_r]}
	if A not in E:return jsonify({_C:_B,_F:_Al})
	if not _compose_path_allowed(C,A):return jsonify({_C:_B,_F:_B7})
	D=make_runner(C)
	try:
		B,F,G=D.run(_Af%shell_quote(A),timeout=20)
		if G!=0 or not B.strip():return jsonify({_C:_B,_F:'读不到文件：'+(F.strip()[:150]or'内容为空')})
		if len(B)>200000:return jsonify({_C:_B,_F:'文件超过 200KB，请到 NAS 上手动编辑'})
		return jsonify({_C:_A,_i:A,_AX:B})
	except Exception as H:return jsonify({_C:_B,_F:str(H)})
	finally:D.close()
@app.route('/api/compose/write',methods=[_g])
def api_compose_write():
	I='cp %s %s';J=load_cfg();K=request.get_json(force=_A,silent=_A)or{};B=(K.get(_i)or'').strip();G=K.get(_AX)or'';N={A[_i]for A in _state[_r]}
	if B not in N:return jsonify({_C:_B,_F:_Al})
	if not _compose_path_allowed(J,B):return jsonify({_C:_B,_F:_B7})
	if not G.strip():return jsonify({_C:_B,_F:'内容为空，拒绝保存（想删项目请直接删目录）'})
	if len(G)>200000:return jsonify({_C:_B,_F:'内容超过 200KB，请到 NAS 上手动处理'})
	A=make_runner(J)
	try:
		D=shell_quote(B);E,O,O=A.run("docker ps --filter 'label=com.docker.compose.project.working_dir=%s' --format '{{.Names}}' 2>/dev/null"%shell_quote(B.rsplit(_T,1)[0]),timeout=20);L=[A.strip()for A in E.splitlines()if A.strip()]
		if L:return jsonify({_C:_B,_F:'项目还在运行（如 %s），先停止再改 compose'%L[0]})
		F='%s.bak-%s'%(B,time.strftime('%Y%m%d-%H%M%S'));E,H,C=A.run(I%(D,shell_quote(F)),timeout=15)
		if C!=0:return jsonify({_C:_B,_F:'备份失败（%s），原文件未改动。可能是账号没写权限，到 NAS 上手动改'%(H.strip()[:120]or'未知')})
		C,P=A.write_file(B,G)
		if C!=0:A.run(I%(shell_quote(F),D),timeout=15);return jsonify({_C:_B,_F:'写入失败（%s），已还原备份'%(P.strip()[:120]or'未知')})
		E,H,C=A.run('docker compose -f %s config -q 2>&1'%D,timeout=30)
		if C!=0:A.run(I%(shell_quote(F),D),timeout=15);Q=(H or E or'').strip();M=[A for A in Q.splitlines()if A.strip()];return jsonify({_C:_B,_F:'YAML 校验不通过，已还原备份。'+(M[0][:200]if M else'详见 compose 语法')})
		return jsonify({_C:_A,'backup':F})
	except Exception as R:return jsonify({_C:_B,_F:str(R)})
	finally:A.close()
_SPEEDTEST_SAMPLE=4194303
def _parse_image_ref(image):
	'镜像名 -> (host 显示名, registry 主机名, repo 路径, tag)；Hub 无前缀的官方镜像补 library/\n    支持 compose 里原样粘贴的 image: xxx 格式（前缀自动剥掉）';B=image.split(',')[0].strip();B=re.sub('^image\\s*:\\s*','',B,flags=re.I)
	if'@'in B:B=B.split('@')[0]
	C=B.split(_T)
	if len(C)>=2 and('.'in C[0]or _b in C[0]or C[0]==_B2):D=C[0];A=_T.join(C[1:])
	else:D,A=_A1,B
	E=_Ah
	if _b in A:A,E=A.rsplit(_b,1)
	F=_A_ if D==_A1 else D
	if D==_A1 and _T not in A:A='library/'+A
	return D,F,A,E
_SPEEDTEST_SH='\nH=\'%%REG%%\'; R=\'%%REPO%%\'; T=\'%%TAG%%\'\nACC=\'application/vnd.oci.image.index.v1+json,application/vnd.oci.image.manifest.v1+json,application/vnd.docker.distribution.manifest.list.v2+json,application/vnd.docker.distribution.manifest.v2+json\'\nAUTHHDR=$(curl -s -m 15 -D - -o /dev/null -H "Accept: $ACC" "https://$H/v2/" | tr -d \'\\r\' | grep -i \'^www-authenticate:\' | head -1)\nTOK=""\nif printf \'%s\' "$AUTHHDR" | grep -qi bearer; then\n  REALM=$(printf \'%s\' "$AUTHHDR" | sed -n \'s/.*realm="\\([^"]*\\)".*/\\1/Ip\' | head -1)\n  SVC=$(printf \'%s\' "$AUTHHDR" | sed -n \'s/.*service="\\([^"]*\\)".*/\\1/Ip\' | head -1)\n  # scope 必须用真实镜像名——不能用挑战里的占位符（ghcr.io 的 ping 会返回 user/image）\n  if [ -n "$REALM" ]; then\n    URL="$REALM"; case "$URL" in *\\?*) ;; *) URL="$URL?";; esac\n    [ -n "$SVC" ] && URL="$URL&service=$SVC"\n    URL="$URL&scope=repository:$R:pull"\n    TOK=$(curl -s -m 15 "$URL" | grep -o \'"\\(access_token\\|token\\)":"[^"]*"\' | head -1 | sed \'s/.*:"//;s/"$//\')\n  fi\nfi\nMC=$(curl -s -m 30 -o /tmp/.dbd_manifest -w \'%{http_code}\' -H "Accept: $ACC" ${TOK:+-H "Authorization: Bearer $TOK"} "https://$H/v2/$R/manifests/$T")\nM=$(cat /tmp/.dbd_manifest 2>/dev/null)\nrm -f /tmp/.dbd_manifest\nif [ "$MC" = "000" ]; then echo "SPEEDTEST|0|000|0|连不上该源（超时/被墙/无 curl）"; exit 0; fi\nif printf \'%s\' "$M" | head -c 1 | grep -q \'<\'; then echo "SPEEDTEST|0|$MC|0|站点返回网页（被 Cloudflare 类人机校验拦截）"; exit 0; fi\nDGX=\'"digest"[[:space:]]*:[[:space:]]*"sha256:[a-f0-9]+"\'  # 兼容带空格的美化 JSON（ghcr.io 就是这种）\nif printf \'%s\' "$M" | grep -q \'"manifests"\'; then\n  D=$(printf \'%s\' "$M" | grep -oE "$DGX" | head -1 | grep -oE \'sha256:[a-f0-9]+\')\n  [ -n "$D" ] && M=$(curl -s -m 30 -H "Accept: $ACC" ${TOK:+-H "Authorization: Bearer $TOK"} "https://$H/v2/$R/manifests/$D")\nfi\nLD=$(printf \'%s\' "$M" | grep -oE "$DGX" | sed -n \'2p\' | grep -oE \'sha256:[a-f0-9]+\')\nif [ -z "$LD" ]; then\n  echo "SPEEDTEST|0|$MC|0|registry 拒绝或无内容（镜像可能不存在/私有：HTTP $MC）"\n  exit 0\nfi\nRES=$(curl -s -m 30 -L ${TOK:+-H "Authorization: Bearer $TOK"} -r 0-%%SAMPLE%% -o /dev/null \\\n  -w "%{speed_download}|%{http_code}|%{size_download}" "https://$H/v2/$R/blobs/$LD")\necho "SPEEDTEST|$RES"\n'
_HUB_MIRRORS=[_B0,'docker.m.daocloud.io','docker.1panel.live','dockerpull.org','hub.rat.dev','docker.xuanyuan.me',_B1,'dockerproxy.com','docker.mirrors.ustc.edu.cn','hub-mirror.c.163.com','docker.nju.edu.cn']
_GHCR_MIRRORS=['ghcr.chenby.cn','ghcr.dockerproxy.net']
_PROBE_SH='\nR=\'%%REPO%%\'; T=\'%%TAG%%\'\nACC=\'application/vnd.oci.image.index.v1+json,application/vnd.oci.image.manifest.v1+json,application/vnd.docker.distribution.manifest.list.v2+json,application/vnd.docker.distribution.manifest.v2+json\'\nTMPD=$(mktemp -d)\nprobe() {\n  H="$1"\n  AUTHHDR=$(curl -s -m 10 -D - -o /dev/null -H "Accept: $ACC" "https://$H/v2/" | tr -d \'\\r\' | grep -i \'^www-authenticate:\' | head -1)\n  TOK=""\n  if printf \'%s\' "$AUTHHDR" | grep -qi bearer; then\n    REALM=$(printf \'%s\' "$AUTHHDR" | sed -n \'s/.*realm="\\([^"]*\\)".*/\\1/Ip\' | head -1)\n    SVC=$(printf \'%s\' "$AUTHHDR" | sed -n \'s/.*service="\\([^"]*\\)".*/\\1/Ip\' | head -1)\n    if [ -n "$REALM" ]; then\n      URL="$REALM"; case "$URL" in *\\?*) ;; *) URL="$URL?";; esac\n      [ -n "$SVC" ] && URL="$URL&service=$SVC"\n      URL="$URL&scope=repository:$R:pull"\n      TOK=$(curl -s -m 10 "$URL" | grep -o \'"\\(access_token\\|token\\)":"[^"]*"\' | head -1 | sed \'s/.*:"//;s/"$//\')\n    fi\n  fi\n  MC=$(curl -s -m 15 -o /dev/null -w \'%{http_code}\' -H "Accept: $ACC" ${TOK:+-H "Authorization: Bearer $TOK"} "https://$H/v2/$R/manifests/$T")\n  echo "PROBE|$H|$MC" > "$TMPD/$H.res"\n}\nfor H in %%HOSTS%%; do probe "$H" & done\nwait\ncat "$TMPD"/*.res 2>/dev/null\nrm -rf "$TMPD"\n'
@app.route('/api/image/speedtest',methods=[_g])
def api_image_speedtest():
	g='206';f='%%TAG%%';e='%%REPO%%';V='speedtestMirrors';D='bps';G=load_cfg();W=request.get_json(force=_A,silent=_A)or{};K=(W.get(_AS)or'').strip()
	if not K:return jsonify({_C:_B,_F:'没有镜像名'})
	P,h,L,M=_parse_image_ref(K)
	if len(L)>200 or len(M)>100 or _T in M or any(A in L for A in(';','&','|','`','$','\n')):return jsonify({_C:_B,_F:'镜像名不合法'})
	H=[]
	if isinstance((G.get('ui')or{}).get(V),list):H=[str(A).strip().rstrip(_T)for A in G['ui'][V]if str(A).strip()]
	X=[]
	for i in W.get('mirrors')or[]:
		A=str(i).strip().rstrip(_T);A=re.sub(_B8,'',A)
		if A and _T not in A and A not in H and A!=P:H.append(A);X.append(A)
	if X:G.setdefault('ui',{})[V]=H;save_cfg(G)
	j={_A1:_HUB_MIRRORS,'ghcr.io':_GHCR_MIRRORS};E=[]
	for Y in j.get(P,[])+H:
		if Y not in E:E.append(Y)
	B=[];Q=make_runner(G);I,R=[],{}
	if E:
		S=_PROBE_SH.replace(e,L).replace(f,M).replace('%%HOSTS%%',' '.join(E))
		try:N,O,Z=Q.run(S,timeout=90)
		except Exception:N=''
		for J in(N or'').splitlines():
			if not J.startswith('PROBE|'):continue
			k,T,a=(J.split('|')+['',''])[:3]
			if a in(_AI,g):I.append(T)
			elif T:R[T]=a or'000'
		I=[A for A in E if A in I]
	l=[(P,h)]+[(A,A)for A in I]
	try:
		for(b,m)in l:
			C='Docker Hub（官方源）'if b==_A1 else b;S=_SPEEDTEST_SH.replace('%%REG%%',m).replace(e,L).replace(f,M).replace('%%SAMPLE%%',str(_SPEEDTEST_SAMPLE))
			try:N,O,Z=Q.run(S,timeout=100)
			except Exception as n:B.append({_d:C,_C:_B,D:0,_K:'执行失败：'+str(n)[:80]});continue
			J=next((A for A in(N or'').splitlines()if A.startswith('SPEEDTEST|')),'')
			if not J:B.append({_d:C,_C:_B,D:0,_K:('超时'if Z==124 else'无返回')+(O.strip()[:60]if O and O.strip()else'')});continue
			k,o,F,c,U=(J.split('|')+['','',''])[:5]
			try:d=float(o)
			except ValueError:d=.0
			if F in(_AI,g):B.append({_d:C,_C:_A,D:d,_K:'实测下载 %.2f MB'%(float(c)/1048576)if c else'实测成功'})
			elif F=='403':B.append({_d:C,_C:_B,D:0,_K:U or'接口被站点拦截（Cloudflare 类），docker 实际拉取可能仍可用'})
			elif F=='404':B.append({_d:C,_C:_B,D:0,_K:'该源上没有这个镜像'})
			elif F=='401':B.append({_d:C,_C:_B,D:0,_K:'需要登录（私有镜像？）'})
			else:B.append({_d:C,_C:_B,D:0,_K:(U+' 'if U else'')+('HTTP '+F if F else'网络不通')})
	finally:Q.close()
	p=re.sub(_Am,'',K.split(',')[0].strip(),flags=re.I).strip();return jsonify({_C:_A,_AS:K,'input':p,'results':B,'probe':{'usable':I,'dead':[{_d:A,_A8:R[A]}for A in E if A in R]}})
_INFO_CACHE={}
_INFO_LOCK=threading.Lock()
_INFO_CACHE_FILE=DATA_DIR/'repo_info_cache.json'
_INFO_CACHE_TTL=604800
def _load_info_cache():
	'启动时把上次落盘的简介缓存读回来（过期的不丢，仍可作为兜底显示）。'
	try:
		if _INFO_CACHE_FILE.is_file():
			A=json.loads(_INFO_CACHE_FILE.read_text(encoding=_f))
			if isinstance(A,dict):_INFO_CACHE.update({B:A for(B,A)in A.items()if isinstance(A,dict)})
	except Exception:0
_load_info_cache()
_GH_API_MIRRORS='https://gh-proxy.com/https://api.github.com','https://api.github.com'
_GH_MIRROR_STATE={_C:_X}
_GH_MIRROR_LOCK=threading.Lock()
_DIRECT_OPENER=urllib.request.build_opener(urllib.request.ProxyHandler({}))
def _fetch_bytes(url,headers,timeout):
	'取内容：先直连，失败再走系统代理。两个都失败就抛最后一个错误。';A=timeout;B=_X
	for C in(_DIRECT_OPENER,_X):
		try:
			D=urllib.request.Request(url,headers=headers)
			with C.open(D,timeout=A)if C else urllib.request.urlopen(D,timeout=A)as E:return E.read()
		except Exception as F:B=F
	raise B
def _gh_api_json(path,kind='repo'):
	'按顺序试各个 GitHub API 入口，返回解析好的 dict；全失败抛最后一个异常。\n\n    path 形如 "/repos/owner/repo"。gh-proxy.com 是「前缀拼接」式转发，\n    拼成 https://gh-proxy.com/https://api.github.com/repos/owner/repo 就能拿到原始 JSON。\n    主通路状态会被记忆：一旦确认可用，后续不再浪费时间先撞直连（那条路可能要等 20s 超时）。\n    ';B=list(_GH_API_MIRRORS)
	if _GH_MIRROR_STATE[_C]is _A:0
	elif _GH_MIRROR_STATE[_C]is _B:B=B[1:]+B[:1]
	C=_X
	for(H,D)in enumerate(B):
		try:
			E=_fetch_bytes(D+path,{_B5:_B6+APP_VERSION,'Accept':'application/vnd.github+json'},15);A=json.loads(E.decode(_f,_s));F=isinstance(A,dict)and(_AX in A and kind==_An or kind!=_An and(A.get(_A9)or A.get(_D)or _Ao in A))
			if F:
				with _GH_MIRROR_LOCK:_GH_MIRROR_STATE[_C]=D==_GH_API_MIRRORS[0]
				return A
			C=ValueError('返回内容不是仓库信息')
		except Exception as G:
			C=G
			if D==_GH_API_MIRRORS[0]:
				with _GH_MIRROR_LOCK:_GH_MIRROR_STATE[_C]=_B
	raise C
def _gh_repo_from_image(img):
	'从镜像名推出 GitHub 仓库（owner/repo）。不是 GitHub 系就返回 None。\n\n    能识别：ghcr.io/owner/repo、ghcr.chenby.cn/owner/repo（ghcr 加速域名）。\n    Docker Hub 的 author/name 也可能是 GitHub 仓库，但无法可靠判断，不猜。\n    ';A=re.sub(_Am,'',(img or'').strip(),flags=re.I);A=A.split('@')[0]
	if _b in A.rsplit(_T,1)[-1]:A=A.rsplit(_b,1)[0]
	D=A.lower()
	for C in('ghcr.io/','ghcr.chenby.cn/','ghcr.dockerproxy.net/'):
		if D.startswith(C):
			E=A[len(C):];B=E.split(_T)
			if len(B)>=2:return B[0]+_T+B[1]
def _split_image_ref(img):
	'把镜像名拆成 (registry, owner, name)。处理加速域名、aliyun 个人版仓库、tag/digest。';B=re.sub(_Am,'',(img or'').strip(),flags=re.I);B=B.split('@')[0]
	if _b in B.rsplit(_T,1)[-1]:B=B.rsplit(_b,1)[0]
	A=B.split(_T);C=''
	if len(A)>=3 or len(A)==2 and('.'in A[0]or _b in A[0]):
		if'.'in A[0]or _b in A[0]:C=A.pop(0)
	if len(A)==1:return C,'',A[0]
	return C,A[0],A[1]
_SEARCH_LOCK=threading.Lock()
_SEARCH_TIMES=[]
_SEARCH_PER_MIN=24
def _search_throttle():
	'搜索接口额度只有 30 次/分钟，超了整个功能全挂。这里做滑动窗口限速：\n    满了就等最早那次过期。宁可慢一点，也不要触发 403 导致所有项目都拿不到。'
	while _A:
		with _SEARCH_LOCK:
			A=time.time()
			while _SEARCH_TIMES and A-_SEARCH_TIMES[0]>60:_SEARCH_TIMES.pop(0)
			if len(_SEARCH_TIMES)<_SEARCH_PER_MIN:_SEARCH_TIMES.append(A);return
			B=60-(A-_SEARCH_TIMES[0])+.3
		time.sleep(max(.3,min(B,5)))
def _hub_search(name,owner):
	'用 GitHub 搜索找镜像对应的源码仓库，返回 (repo_full_name, 判定强度)。\n\n    判定强度：\n      exact  —— 作者名下搜到、仓库名完全一致（或包含镜像名）→ 可信，可直接采用\n      likely —— 全站同名且星数最高、且星数够高（≥300）→ 大概率是同一个项目\n      None   —— 搜不到 / 不可信 → 返回 (None, None)，绝不硬填\n    为什么要分强弱：实测「按同名取最高星」会出错（ipsec-vpn 会误配 ★1 的野仓库，\n    真仓库是 hwdsl2/docker-ipsec-vpn-server ★7171）。错了等于给用户假官网，比不显示更糟。\n    ';H='likely';D=owner;C=name;import urllib.parse;E=[]
	if D:E.append(('user:%s %s'%(D,C),_AF))
	E.append(('%s in:name'%C,H))
	for(J,K)in E:
		try:_search_throttle();L=_gh_api_json('/search/repositories?q='+urllib.parse.quote(J)+'&per_page=20')
		except Exception:continue
		F=L.get(_Ao)or[]
		if not F:continue
		A=C.lower()
		for G in F:
			I=(G.get(_E)or'').lower();M=((G.get('owner')or{}).get('login')or'').lower()
			if M==(D or'').lower()and(I==A or A in I):return G.get(_A9),_AF
		if K==H:
			if len(A.replace('-',''))<6 and'-'not in A:continue
			B=[B for B in F if(B.get(_E)or'').lower()==A];B.sort(key=lambda r:-(r.get(_Ap)or 0))
			if B and(B[0].get(_Ap)or 0)>=300:return B[0].get(_A9),H
	return _X,_X
def _gh_readme(repo):
	'取仓库 README 原文。只在 GitHub API 的 description/homepage 都空时才调用，\n       省请求。返回 decoded text 或 None（没 README / 接口挂了）。'
	try:
		B=_gh_api_json(_Aq+repo+'/readme',kind=_An);A=B.get(_AX)
		if not A:return
		return base64.b64decode(A).decode(_f,errors='replace')
	except Exception:return
def _readme_desc(text):
	'从 README 里提取第一段有效文字当简介——只取仓库里真实写的内容，不生成。\n       跳过标题、图片、徽章、表格、代码块；剥掉 HTML 标签和 markdown 加粗。'
	if not text:return''
	for B in text.splitlines():
		A=B.strip()
		if not A or A.startswith('#')or A.startswith('!['):continue
		if A.startswith('---')or A.startswith('```')or A.startswith('|'):continue
		A=re.sub('<[^>]+>','',A).strip()
		if not A or A.startswith('[')or A.startswith('<'):continue
		A=A.replace('**','').strip()
		if len(A)<12:continue
		return A[:300]
	return''
def _gh_favicon(repo,branch):
	'优先用仓库根目录的 favicon.png / favicon.ico —— 这是作者专门做的小图标，\n       比 README 里那张带文字的大 logo 适合 30px 的位置（实测 DockerBuddy 就是这种情况）。\n       用 contents API 判断文件是否存在（HEAD 请求实测被挡，GET 才通）。'
	try:
		A=_gh_api_json(_Aq+repo+'/contents/')
		if not isinstance(A,list):return''
		C={A.get(_E,'').lower()for A in A}
		for B in(_B3,'favicon.ico'):
			if B in C:return _B9%(repo,branch or _AU,B)
	except Exception:0
	return''
def _readme_logo(text,repo,branch):
	'README 里第一张图片当项目 logo；相对路径转 raw.githubusercontent.com。';C=text
	if not C:return''
	B=re.search('<img[^>]+src=["\\\']([^"\\\']+)["\\\']',C,re.I)
	if not B:B=re.search('!\\[[^\\]]*\\]\\(([^)]+)\\)',C)
	if not B:return''
	A=(B.group(1)or'').strip()
	if A.startswith('http://')or A.startswith('https://'):return A
	if A.startswith('data:'):return''
	A=A.lstrip('./');return _B9%(repo,branch or _AU,A)
def fetch_repo_info(img):
	'查镜像对应的仓库信息。返回 dict（desc/home/gh/src/stars）或 None（查不到）。\n\n    数据通路（2026-12-19 实测结论，不是猜的）：\n      1. gh-proxy.com 转发 GitHub API —— 主通路。国内可通，额度由镜像服务器承担，\n         不受本机 60 次/小时匿名额度限制；返回原始 JSON，desc / homepage /\n         html_url / stargazers_count 一次全拿到。\n      2. api.github.com 直连 —— 本机能直连时的快速路径。\n      3. github.com 网页解析 —— 已放弃：实测直连不通、走代理 502，留代码是多余负担，\n         且网页版对没写简介的仓库会塞「Contribute to ... development」噪音文案。\n    结果落盘缓存 7 天：省请求、断网时还能显示上次抓到的内容。\n    ';P='html_url';F=img;M='img:'+(F or'').strip().lower();N=time.time()
	with _INFO_LOCK:
		G=_INFO_CACHE.get(M)
		if G and N-G.get('at',0)<_INFO_CACHE_TTL:return G
	A=_gh_repo_from_image(F);C=_AF if A else _X
	if not A:
		R,H,I=_split_image_ref(F)
		if H and I:
			try:B=_gh_api_json('/repos/%s/%s'%(H,I));A,C=B.get(_A9),_AF
			except Exception:A,C=_hub_search(I,H)
	if not A:return
	try:B=_gh_api_json(_Aq+A)
	except Exception:return
	J=(B.get('description')or'').strip();Q=(B.get('homepage')or'').strip();O='';D=''
	if C==_AF:
		K=B.get('default_branch')or _AU;L=_gh_readme(A)if not J else _X
		if L:J=_readme_desc(L);D=_readme_logo(L,A,K)
		O='https://raw.githubusercontent.com/%s/%s/favicon.png'%(A,K)
		if not D:D='https://raw.githubusercontent.com/%s/%s/logo.png'%(A,K)
	E={'desc':J,_O:Q,_AY:O,'logo_alt':D,_M:B.get(P)or'https://github.com/'+A,'stars':int(B.get(_Ap)or 0),_A9:B.get(_A9)or A,'repo':B.get(_A9)or A,'src':'github'if C==_AF else'github-guess','trust':C,'at':N};E[P]=E[_M]
	with _INFO_LOCK:
		_INFO_CACHE[M]=E
		try:_INFO_CACHE_FILE.write_text(json.dumps(_INFO_CACHE,ensure_ascii=_B,indent=1),encoding=_f)
		except Exception:0
	return E
_INFO_BG_QUEUE={}
_INFO_BG_LOCK=threading.Lock()
_INFO_BG_RUNNING=_B
_INFO_BG_DONE={}
def _info_bg_worker():
	'在后台逐个处理待查项目。结果写进 _INFO_CACHE（落盘），前端下次调用自然就能取到。';global _INFO_BG_RUNNING
	try:
		while _A:
			with _INFO_BG_LOCK:
				if not _INFO_BG_QUEUE:break
				A,C=next(iter(_INFO_BG_QUEUE.items()));del _INFO_BG_QUEUE[A]
			try:
				B=fetch_repo_info(C)
				if B:
					with _INFO_BG_LOCK:_INFO_BG_DONE[A]=B
			except Exception:0
			time.sleep(.3)
	finally:
		with _INFO_BG_LOCK:_INFO_BG_RUNNING=_B
@app.route('/api/project/info',methods=[_g])
def api_project_info():
	'批量查项目简介：{items:[{path,name,img}]} -> {ok, infos:{path:{...}}}\n\n    前端扫完项目后调用一次，把能自动拿到的简介一次性取回来。\n    手动填的（ui.projectNotes）由前端优先使用，这里只给「自动嗅探结果」。\n    ';G=request.get_json(force=_A,silent=_A)or{};H=G.get(_Ao)or[];global _INFO_BG_RUNNING;E={};I=time.time();A=[]
	for F in H[:80]:
		B=(F.get(_i)or'').strip();C=(F.get('img')or'').strip()
		if not B or not C:continue
		J='img:'+C.lower()
		with _INFO_LOCK:D=_INFO_CACHE.get(J)
		if D and I-D.get('at',0)<_INFO_CACHE_TTL:E[B]=D
		else:A.append((B,C))
	if A:
		with _INFO_BG_LOCK:_INFO_BG_QUEUE.update({A:B for(A,B)in A})
		if not _INFO_BG_RUNNING:_INFO_BG_RUNNING=_A;threading.Thread(target=_info_bg_worker,daemon=_A).start()
	return jsonify({_C:_A,'infos':E,'pending':len(A)})
@app.route('/api/project/info/ready',methods=['GET'])
def api_project_info_ready():
	'前端轮询：取后台刚补齐的简介 + 还有多少在查。\n    返回后清空已取走的，避免重复传输。'
	with _INFO_BG_LOCK:A=dict(_INFO_BG_DONE);_INFO_BG_DONE.clear();B=len(_INFO_BG_QUEUE);C=_INFO_BG_RUNNING
	return jsonify({_C:_A,'infos':A,'pending':B,_Ag:C})
@app.route('/api/project/logo/upload',methods=[_g])
def api_project_logo_upload():
	'项目 Logo：直接粘贴剪贴板图片。前端把图片读成 data:image/...;base64 传上来，\n       这里存到 logos/project_<路径hash>.<ext>，返回可直接放进 <img src> 的 URL。\n       不用外部图床、不依赖 GitHub 网络，粘上就能用。';import hashlib as E;A=request.get_json(silent=_A)or{};C=A.get(_AS)or'';D=(A.get(_i)or'').strip()
	if not C:return jsonify({_C:_B,_AA:'没有图片数据'})
	if not D:return jsonify({_C:_B,_AA:'缺少项目路径'})
	B='project_'+E.md5(D.encode(_f)).hexdigest()[:16];F,G=save_logo(B,C,A.get('ext')or'')
	if not F:return jsonify({_C:_B,_AA:G})
	H=next((A for A in ALLOWED_LOGO_EXT if(LOGO_DIR/(B+'.'+A)).is_file()),_AJ);return jsonify({_C:_A,'url':_BA%(B,H,int(time.time()))})
@app.route('/api/scan',methods=[_g])
def api_scan():
	D=load_cfg()
	try:
		E=time.time();B=scan_all(D)
		with _cfg_lock:C={A[_i]:(A.get(_u),A.get(_v))for A in _state[_r]}
		for A in B:
			if A[_i]in C and C[A[_i]][0]:A[_u],A[_v]=C[A[_i]]
		_state[_r]=B;_state[_Ab]=time.time();return jsonify({_C:_A,_r:B,'count':len(B),'ms':int((time.time()-E)*1000)})
	except Exception as F:return jsonify({_C:_B,_F:str(F)}),200
@app.route('/api/projects')
def api_projects():return jsonify({_C:_A,_r:_state[_r],'scanAt':_state[_Ab],_A5:_state[_A5],'done':_state[_AN],'total':_state[_Ac],_F:_state.get(_AD,''),_AO:_state.get(_AO,'')})
@app.route('/api/check',methods=[_g])
def api_check():
	'启动版本检测（后台线程）'
	if _state[_A5]:return jsonify({_C:_B,_F:'检测正在进行中'}),200
	D=load_cfg();E=request.get_json(force=_A,silent=_A)or{};B=E.get('names');C=_state[_r]
	if B:A=[A for A in C if A[_E]in B]
	else:A=C
	if not A:return jsonify({_C:_B,_F:'没有可检测的项目，请先扫描'}),200
	def F():
		try:check_versions(D,A)
		except Exception as B:_state[_A5]=_B;_state[_AD]=str(B)
	_state[_AD]='';G=threading.Thread(target=F,daemon=_A);G.start();return jsonify({_C:_A,'total':len(A)})
@app.route('/api/net/detect')
def api_net_detect():
	'一键检测 NAS 当前的网络出口状态：HTTP 代理 / 直连 / L2TP 拨号。\n       只读，不修改任何配置。判断依据全部来自 NAS 的真实运行状态。';K=load_cfg();B=make_runner(K)
	try:
		B.connect();L,A,A=B.run("docker info 2>/dev/null | grep -iE 'HTTP Proxy|HTTPS Proxy'",timeout=25);F=[A.strip()for A in L.splitlines()if A.strip()];G,A,A=B.run('cat /etc/docker/daemon.json 2>/dev/null',timeout=15);C={}
		if G.strip():
			try:M=json.loads(G);C=M.get('proxies')or{}
			except Exception:0
		N,A,A=B.run("ip -o link show 2>/dev/null | grep -iE 'ppp|l2tp|tun|tap|wg|vpn' || true",timeout=15);H=[A.strip()for A in N.splitlines()if A.strip()];O,A,A=B.run('ip route show default 2>/dev/null | head -3',timeout=15);P=[A.strip()for A in O.splitlines()if A.strip()];I=C.get('http-proxy')or'';J=C.get('https-proxy')or''
		if I or J or F:D=_c;E='走 HTTP 代理'
		elif H:D='l2tp';E='走本机 VPN / L2TP 拨号'
		else:D=_AV;E='直连（未走代理）'
		return jsonify({_C:_A,'mode':D,'summary':E,'httpProxy':I,'httpsProxy':J,'noProxy':C.get('no-proxy')or'','dockerInfoProxy':F,'vpnIfaces':H,'routes':P})
	except Exception as Q:return jsonify({_C:_B,_F:str(Q)}),200
	finally:B.close()
@app.route('/api/proxy/status')
def api_proxy_status():
	'读 NAS 上 docker 的代理配置';E=load_cfg();A=make_runner(E)
	try:A.connect();F,B,B=A.run("docker info 2>/dev/null | grep -iE 'HTTP Proxy|HTTPS Proxy|No Proxy'",timeout=25);C=[A.strip()for A in F.splitlines()if A.strip()];G=_AT;D,B,J=A.run('sudo -n cat %s 2>/dev/null || echo NOACCESS'%G,timeout=15);H='NOACCESS'not in D and D.strip();return jsonify({_C:_A,_c:C,'configured':bool(C),'confExists':bool(H)})
	except Exception as I:return jsonify({_C:_B,_F:str(I)}),200
	finally:A.close()
@app.route('/api/proxy/apply',methods=[_g])
def api_proxy_apply():
	C=request.get_json(force=_A)or{};E=load_cfg();A=C.get('url')
	if not A:return jsonify({_C:_B,_F:'缺少代理地址'}),200
	F=C.get('noProxy')or'localhost,127.0.0.1,192.168.0.0/16';G=_AT;H='mkdir -p /etc/systemd/system/docker.service.d && printf \'[Service]\\nEnvironment="HTTP_PROXY=%s"\\nEnvironment="HTTPS_PROXY=%s"\\nEnvironment="NO_PROXY=%s"\\n\' > %s && systemctl daemon-reload && systemctl restart docker && sleep 2 && docker info 2>/dev/null | grep -iE \'HTTP Proxy|HTTPS Proxy\''%(A,A,F,G);B=make_runner(E)
	try:B.connect();I,J,D=B.run(H,timeout=180,sudo=_A);return jsonify({_C:D==0,'out':I,_AA:J,_A8:D})
	except Exception as K:return jsonify({_C:_B,_F:str(K)}),200
	finally:B.close()
@app.route('/api/proxy/off',methods=[_g])
def api_proxy_off():
	A=_AT;C="cp %s %s.bak 2>/dev/null; rm -f %s; systemctl daemon-reload && systemctl restart docker && sleep 2 && docker info 2>/dev/null | grep -iE 'HTTP Proxy|HTTPS Proxy' || echo 'PROXY_OFF'"%(A,A,A);D=load_cfg();B=make_runner(D)
	try:B.connect();E,F,G=B.run(C,timeout=180,sudo=_A);return jsonify({_C:G==0,'out':E,_AA:F})
	except Exception as H:return jsonify({_C:_B,_F:str(H)}),200
	finally:B.close()
@app.route('/api/shutdown',methods=[_g])
def api_shutdown():
	A=request.environ.get('werkzeug.server.shutdown')
	if A:A()
	return jsonify({_C:_A})
LAN_BLOCKLIST=[('proxifier','Proxifier 是客户端规则转发工具，它按规则把本机流量转给上游代理，自己不对外提供代理端口，NAS 连不进去'),('tun2socks','Tun2Socks 是把 TUN 流量转给上游的转发器，不是代理服务器，不能被 NAS 连入'),('sockscap','SocksCap 是客户端挂钩工具，只作用于本机进程，不对外提供代理端口'),('proxychains','ProxyChains 是 Linux 下的命令行转发器，只接管被它启动的进程，不监听端口'),('netch','Netch 是客户端转发工具，按规则转发本机流量，不对外提供可连入的代理端口'),('proxycap','ProxyCap 是客户端规则转发工具，不对外提供代理服务端口'),('expressvpn','ExpressVPN 等商业 VPN 客户端走虚拟网卡改路由，不开放 HTTP/SOCKS 代理端口'),('nordvpn','NordVPN 客户端走虚拟网卡，不开放标准代理端口给局域网'),('surfshark','Surfshark 客户端走虚拟网卡，不开放标准代理端口给局域网'),('cyberghost','CyberGhost 客户端走虚拟网卡，不开放标准代理端口给局域网'),('pia',_BB),('privateinternetaccess',_BB),('windscribe','Windscribe 客户端走虚拟网卡（需额外开「代理」功能才行）'),('openvpn','OpenVPN 官方客户端是纯 VPN 隧道，不开 HTTP/SOCKS 代理端口。要共享给局域网请改用清单里的「gluetun (OpenVPN)」容器方案'),('wireguard','WireGuard 是 VPN 隧道，不是 HTTP/SOCKS 代理。要用它请走清单里的「gluetun (OpenVPN)」，同一容器也支持 WireGuard'),('softether','SoftEther VPN 是 VPN 隧道，不是 HTTP/SOCKS 代理'),('迅游',_BC),('xunyou',_BC),('uu加速',_BD),('网易uu',_BD),('雷神加速','雷神加速器是游戏加速专线，不提供标准 HTTP/SOCKS 代理端口'),('奇游','奇游加速器是游戏加速专线，不提供标准 HTTP/SOCKS 代理端口'),('熊猫加速','熊猫加速器是游戏加速专线，不提供标准 HTTP/SOCKS 代理端口'),('海豚加速','海豚加速器是游戏加速专线，不提供标准 HTTP/SOCKS 代理端口'),('watt toolkit',_BE),('steam++',_BE),('switchyomega',_BF),('proxy switchy',_BF)]
_ZW=' \t\xa0\u3000-_./\\()（）[]【】{}·、,，。:：;；+&'
_ZW_TABLE={ord(A):_X for A in _ZW}
_SEP_TABLE={ord(A):' 'for A in _ZW}
def _fold(s):
	'全角转半角：Ｎ → N、Ａ → A、１ → 1。中文标点不受影响。'
	if not s:return''
	B=[]
	for A in str(s):
		C=ord(A)
		if 65281<=C<=65374:A=chr(C-65248)
		B.append(A)
	return''.join(B)
def norm_name(s):'软件名归一化：全角转半角 → 去掉分隔符 → 小写。\n\n    结果用于「整体是否同一个名字」的判断，例如：\n      "v2rayN" / "V2RAYN" / "v2ray-n" / "ｖ２ｒａｙＮ" 归一化后都是 "v2rayn"。\n    这正是用户要的「通配」——英文名字里任何一个字母大小写不同，视为同一个软件。\n    ';return _fold(s).strip().translate(_ZW_TABLE).lower()
def name_tokens(s):'按分隔符切词并小写，用于短英文键的整词匹配。';A=_fold(s).strip().translate(_SEP_TABLE);return[A for A in re.split('\\s+',A)if A]
def norm_name_hit(key,target):
	'判断 key 是否命中 target —— 大小写通配，兼顾全角与分隔符。\n\n    规则分两档：\n      1. 长短键（≥4 个字符，或含中文）：归一化后做**子串**包含。\n         这样 "Proxifier 4.8" 命中 "proxifier"、"网易UU加速器" 命中 "uu加速"。\n      2. 短英文键（纯字母数字且 <4 个字符，如 pia）：要求**整词**出现。\n         否则 "pia" 会命中 "utopia" / "sepia" 这类词里的字母串，误拦无关软件。\n    ';C=target;A=norm_name(key);B=norm_name(C)
	if not A or not B:return _B
	if A==B:return _A
	D=len(A)<4 and re.fullmatch(_Ar,A)is not _X
	if D:return A in name_tokens(C)
	return A in B
def check_lan_blocked(name):
	'判断软件名是否命中「不支持局域网代理」黑名单。\n\n    返回 (blocked: bool, key: str, reason: str)。\n    匹配大小写不敏感、全角半角等同、忽略空格/横线等分隔符。\n    '
	for(A,B)in LAN_BLOCKLIST:
		if norm_name_hit(A,name):return _A,A,B
	return _B,'',''
def _name_similar(nn,pn,raw_name,raw_target):
	'返回相似度分数，0 表示不相关。';B=nn;A=pn
	if not B or not A:return 0
	if B==A:return 3000+len(A)
	C=len(B)<4 and re.fullmatch(_Ar,B)is not _X
	if C:
		if B in name_tokens(raw_target):return 2000+len(B)
	elif len(B)>=3 and B in A:return 2000+len(B)
	D=len(A)<4 and re.fullmatch(_Ar,A)is not _X
	if D:
		if A in name_tokens(raw_name):return 1000+len(A)
	elif len(A)>=3 and A in B:return 1000+len(A)
	return 0
def _hit_exact(cfg,name):
	'只在「归一化后完全相等」时返回已有条目，用于黑名单前的白名单放行。\n\n    与 find_existing_proxy 的区别：那个会做模糊包含（"Clash Verge" ⊂ "Clash Verge Rev"），\n    对「添加」是好事，但拿来给黑名单放行会误伤 —— 用户填 "OpenVPN" 会被模糊匹配到\n    "gluetun (OpenVPN)" 而被放行。所以这里只认严格同名。\n    ';B=norm_name(name)
	if not B:return
	for A in all_proxies(cfg):
		if A.get(_D)==_w:continue
		if norm_name(A.get(_E))==B:return A
def find_existing_proxy(cfg,name):
	'在预设 + 自定义里找同名软件，返回 all_proxies() 里的那一条；找不到返回 None。\n\n    多条命中时取分数最高者（完全相等 > 用户填的更具体 > 库里的更具体）。\n    ';B=norm_name(name)
	if not B:return
	C,D=_X,0
	for A in all_proxies(cfg):
		if A.get(_D)==_w:continue
		E=A.get(_E)or'';F=_name_similar(B,norm_name(E),name,E)
		if F>D:C,D=A,F
	return C
PROXY_PRESETS=[{_D:_As,_E:'Hiddify',_H:_N,_G:'12338',_Y:['12334','12335','12336','12337','12339'],_K:'mixed 端口，HTTP/SOCKS5 同一端口',_O:'https://hiddify.com/',_M:'https://github.com/hiddify/hiddify-app',_U:_A,_V:'设置 → 入站 → 局域网共享：开「安全 VPN 共享」',_Z:_j,_Q:['设置 → 入站：确认「服务模式」是「仅代理服务」','同一页往下找「局域网共享」，打开「安全 VPN 共享」总开关','「共享端口」填 12338（与这里默认端口一致；改了这里也要改成一样）','下面的「代理密钥」就是密码：点右侧眼睛图标显示，把它填到「连接设置 → 密码」','「其他端口 → 本地直连端口」12337 是给本机直连用的，不是给NAS连的，别填这个','最后在 Windows 防火墙里放行 Hiddify（专用+公用都勾上）'],_x:_A,_j:_As,'authHint':'Hiddify 的局域网共享必须带「代理密钥」，在 设置 → 入站 → 局域网共享 → 代理密钥 里看',_P:[_S,_W,_k],_R:{_I:_At,_J:_L,_a:'H'}},{_D:'clashparty',_E:'Clash Party',_H:_N,_G:_A2,_Y:[_AG,_AZ],_K:'原 Mihomo Party；mihomo 内核 GUI，混合端口',_O:'https://clash.party/',_M:'https://github.com/mihomo-party-org/clash-party',_U:_A,_V:'设置 → 打开「允许局域网连接」(allow-lan)',_Z:_e,_Q:['打开 Clash Party → 「设置」','打开「允许局域网连接」(Allow LAN)','同一页看「混合端口」，常见默认 7890（老版本可能是 7897），以界面显示为准','保存后重启内核；报端口被占用就换一个端口，两边同步改','最后在 Windows 防火墙放行 Clash Party'],_P:[_S,_W,_k],_R:{_I:'#EA580C',_J:_L,_a:'CP'}},{_D:'clashverge',_E:'Clash Verge Rev',_H:_N,_G:_AZ,_Y:[_A2,'7898'],_K:'mixed-port 默认 7897',_O:'https://clash-verge-rev.github.io/',_M:'https://github.com/clash-verge-rev/clash-verge-rev',_U:_A,_V:'设置 → 允许局域网连接(allow-lan) 打开',_Z:_e,_Q:['打开 Clash Verge Rev → 「设置」','打开「局域网连接」(Allow LAN)；旁边网络小图标点开能看到本机各网卡 IP','同栏「端口设置」里看「混合代理端口」，默认 7897（这里要填一样的）','⚠ 启动时若 7897 被占用，Verge 会临时换端口跑，但设置里显示不变；这时要看「端口设置」窗口里的当前运行端口，别只看设置的 7897','allow-lan 由客户端接管，改订阅 YAML 不生效，必须在设置页改'],_P:[_S,_W,_k],_R:{_I:'#2563EB',_J:_L,_a:'CV'}},{_D:'karing',_E:'Karing',_H:_N,_G:'3067',_Y:['4067','4066','3066','3065'],_K:'混合端口；网络共享端口 4067/4066',_O:'https://karing.app/',_M:'',_U:_A,_V:'设置 → 关新手模式 → 网络共享 → 允许其他主机接入',_Z:_e,_Q:['设置 → 先关闭「新手模式」（不关会隐藏高级项，也不生效）','设置 → 「网络共享」→ 打开「允许其他主机接入」','顺手在「网络接口」记下本机 IP（如 192.168.1.110）','设置 → 「端口」看当前开放端口：基于规则 3067 / 全代理 3066 / 全直连 3065','Windows 防火墙 → 允许应用通过 → 把 karing 的「专用」和「公用」都勾上','⚠ 若连不上就先清空 karing 相关防火墙规则再重新建'],_P:[_S,_W,_k],_R:{_I:'#0D9488',_J:_L,_a:'KA'}},{_D:'flclash',_E:'FlClash',_H:_N,_G:_A2,_Y:[_AG],_K:'mixed-port',_O:'',_M:'https://github.com/chen08209/FlClash',_U:_A,_V:'工具 → 常规 → 打开「局域网代理」',_Z:_e,_Q:['打开 FlClash，确认已连接（有可用配置）','「工具」→「常规」→ 打开「局域网代理」开关','「工具」→「端口」看「混合端口」，默认 7890（改了这里要填一样的）','要密码就开「工具 → 常规 → 本地代理认证」，再点「账户/密码」看凭据','最后在 Windows 防火墙放行 FlClash'],_P:[_S,_W,_k],_R:{_I:'#0EA5E9',_J:_L,_a:'FC'}},{_D:'v2rayn',_E:'v2rayN',_H:_N,_G:_Au,_Y:['10809',_A3],_K:'默认 socks 10808',_O:'',_M:'https://github.com/2dust/v2rayN',_U:_A,_V:'参数设置 → 勾「允许来自局域网的连接」和「为局域网开启新的端口」。局域网端口 = 本机混合端口 + 2（默认 10808 → 10810）。如果自己改过本机端口，局域网端口会跟着变，记得把本程序「连接设置 → 本机代理端口」改成新的局域网端口，不改不生效',_Z:_e,_Q:['「设置 → 参数设置」→ 第一个标签「Core: 基础设置」','勾上「允许来自局域网的连接」','勾了「为局域网开启新的端口」后：局域网端口 = 本机混合端口 + 2（默认 10808 → 局域网 10810）','★ 如果自己手动改过本机混合端口，局域网端口会跟着变成「新端口 + 2」——记得回到本程序「连接设置 → 本机代理端口」改成这个新的局域网端口，不改不生效','不勾「为局域网开启新的端口」时，本机端口直接对局域网开放，两边填同一个数','最准的是主界面底部状态栏「局域网」后面显示的那个端口号；没开显示 none','最后在 Windows 防火墙「允许应用通过」里把 v2rayN 和核心程序（xray.exe）都勾上专用+公用'],_P:[_S,_W],_R:{_I:'#16A34A',_J:_L,_a:'vN'}},{_D:'onexray',_E:'OneXray',_H:_N,_G:'11024',_Y:['11025',_Au],_K:'Xray 内核；10808 只给本机，局域网用 11024',_O:'https://onexray.com/',_M:'https://github.com/YuanDevTeam/OneXray',_U:_A,_V:'Xray → 局域网代理共享：开共享，端口 11024',_Z:_e,_Q:['打开 Xray → 「局域网代理共享」','打开「启用共享」，端口填 11024（1024–65535 内任选，改这里端口要同步改）','要密码就在「认证」里打开「要求认证」并填用户名密码，两种协议共用同一组凭据','保存后必须从 OneXray 里重启一次 VPN 才生效（只保存不重启不生效）','⚠ 不要填 10808：那是本机回环专用，NAS 连不进来'],_P:[_S,_W],_R:{_I:'#65A30D',_J:_L,_a:'OX'}},{_D:'cfw',_E:'Clash for Windows',_H:_N,_G:_A2,_Y:[_AG],_K:'已停更，仓库已删除','stale':_A,_O:'',_M:'',_U:_A,_V:'General → Allow LAN 打开（项目已停更，能用但没人维护）',_Z:_e,_Q:['左侧「General（常规）」页','打开「Allow LAN」开关','同页看「Mixed Port」，默认 7890（这里要填一样的）','⚠ 项目已停更、GitHub 仓库已删除，只能靠旧文档 + 界面，建议换 Clash Verge Rev'],_P:[_S,_W,_k],_R:{_I:'#D97706',_J:_L,_a:'CW'}},{_D:'nekoray',_E:'Nekoray / NekoBox',_H:_N,_G:'2080',_Y:['2081'],_K:'已停止维护','stale':_A,_O:'https://matsuridayo.github.io/',_M:'https://github.com/MatsuriDayo/nekoray',_U:_A,_V:'程序(Program) → 允许其他设备连接',_Z:'issue',_Q:[_BG,'该项打开后自动监听 0.0.0.0:2080（mixed 端口，SOCKS5/HTTP 同口）','端口若不同：首选项 → 基本设置 →「mixed 监听端口」看实际值','⚠ 这个开关在「程序」菜单里，不在「设置」里，很多人找不到'],_P:[_S,_W],_R:{_I:'#DB2777',_J:_L,_a:'NK'}},{_D:'throne',_E:'Throne',_H:_N,_G:'2080',_K:'Nekoray 的续作（2025-07 改名）；sing-box 内核，混合端口 2080，节点自备',_O:'https://throneproj.github.io/',_M:'https://github.com/throneproj/Throne',_U:_A,_V:'程序(Program) → 允许其他设备连接，再重启正在运行的配置档',_Z:_e,_Q:[_BG,'再重启正在运行的配置档（官方原文：restart the running profile）','状态栏显示 Mixed: 192.168.x.x:2080，NAS 就填这个地址和端口','Windows 防火墙弹窗时放行 ThroneCore（或「允许应用通过防火墙」里手动加）','其他设备设 SOCKS5 或 HTTP 代理，填上面的局域网地址 + 2080','混合端口默认 2080；可在 设置 → 基本设置 → 连接 → 本地代理 改监听地址/端口'],_P:[_S,_W],_R:{_I:_At,_J:_L,_a:'TH'}},{_D:'singbox',_E:'sing-box',_H:_N,_G:'2080',_Y:[_A3,_A2],_K:'视配置而定',_O:'https://sing-box.sagernet.org/',_M:'https://github.com/SagerNet/sing-box',_U:_A,_V:'配置里 inbound 的 listen 写成 0.0.0.0（不是 127.0.0.1）',_Z:_e,_Q:['sing-box 是内核，没有图形开关，只能改配置文件','找到 inbound 段，把 "listen": "127.0.0.1" 改成 "listen": "0.0.0.0"','同一段的 "port" 就是这里要填的端口（示例 2080，以你配置为准）','改完重启 sing-box 服务','⚠ 若用图形客户端（如 sing-box for Android/SFA）请在该客户端的设置里开「允许局域网」'],_P:[_S,_W,_k],_R:{_I:'#4F46E5',_J:_L,_a:'SB'}},{_D:_BH,_E:'mihomo（原 Clash.Meta）',_H:_N,_G:_A2,_Y:[_AG,'7892'],_K:'Clash.Meta 已改名 mihomo，同一内核不是两个软件；mixed 端口 7890',_O:'https://wiki.metacubex.one/',_M:'https://github.com/MetaCubeX/mihomo',_U:_A,_V:"配置写 allow-lan: true + bind-address: '*'",_Z:_e,_Q:['Clash.Meta 现在叫 mihomo，配置写法完全没变，旧教程照用',"配置文件里加两行：allow-lan: true 和 bind-address: '*'",'⚠ 只写 allow-lan 不写 bind-address 时，部分版本仍只监听 127.0.0.1，两行都要有','同一份配置里看 mixed-port（默认 7890）；只开 socks 就是 socks-port，只开 http 是 port','改完重启 mihomo 进程/服务','验证：启动日志出现 Mixed(http+socks) proxy listening at: [::]:7890 才算对；显示 127.0.0.1 就是只本机','⚠ 别把 external-controller（9090）当代理端口，那是 Web 面板 API'],_P:[_S,_W,_k],_R:{_I:'#0F766E',_J:_L,_a:'MH'}},{_D:'xray',_E:'Xray',_H:_N,_G:_Au,_Y:['10809',_A3],_K:'Xray-core 内核；10808 socks / 10809 http',_O:'https://xtls.github.io/',_M:'https://github.com/XTLS/Xray-core',_U:_A,_V:'inbound 的 listen 写 0.0.0.0（官方默认就是）',_Z:_e,_Q:['Xray-core 是内核，没有界面，只能改 config.json','找 inbounds 里你要用的那段，确认 "listen": "0.0.0.0"（官方默认值就是 0.0.0.0）','⚠ 写成 127.0.0.1 就只有本机能连；这是最常见的连不上原因','同一段的 "port" 是要填的端口：v2rayN 习惯 socks 10808、http 10809','协议看 "protocol": "socks" 或 "http"；socks 那段要有 "auth": "noauth" 才免密','改完重启 xray 进程','⚠ 若你用的外壳是 v2rayN / OneXray，别直接改它的 config.json（会被覆盖），去外壳设置里开「允许来自局域网」'],_P:[_S,_W],_R:{_I:'#1D4ED8',_J:_L,_a:'XR'}},{_D:_BI,_E:'Hysteria2',_H:_N,_G:_A3,_Y:['8080'],_K:'Hysteria 项目的最新版（v2，原 v1 已移除）；QUIC 协议，socks5 1080 / http 8080',_O:'https://hysteria.network/',_M:'https://github.com/apernet/hysteria',_U:_A,_V:'客户端 socks5.listen 改 0.0.0.0:1080',_Z:_e,_Q:['客户端配置里 socks5 段的 listen 默认是 127.0.0.1:1080，只有本机能连','改成 0.0.0.0:1080','2.4.1 起支持同端口同时跑 socks5 和 http：把 http 段的 listen 也写成 0.0.0.0:1080','想分开就把 http.listen 写成 0.0.0.0:8080','要认证：在 socks5 / http 段里加 username 和 password','⚠ 别和 TUN 模式的 tcpTProxy / udpTProxy 搞混，那些不是给别的机器连的代理端口'],_P:[_S,_W],_R:{_I:'#9F1239',_J:_L,_a:'H2'}},{_D:'naive',_E:'NaiveProxy',_H:_N,_G:_A3,_Y:[],_K:'默认就监听 0.0.0.0；不支持密码认证',_O:_BJ,_M:_BJ,_U:_A,_V:'listen 默认已是 socks://0.0.0.0:1080，可直接用',_Z:_e,_Q:['配置文件 config.json 里的 listen 同时决定「协议」和「监听地址」','官方默认值就是 "socks://0.0.0.0:1080" —— 已经是全网卡监听，不用改就能用','想用 HTTP 代理就写 "http://0.0.0.0:1080"（协议和端口都在 listen 里定，同一端口只能二选一）','⚠ 写成 127.0.0.1 就只有本机能连，NAS 连不进来','改完重启 naive 进程','⚠ naive 的 socks 入口不支持用户名密码认证，别指望在这里填账号'],_P:[_S,_W],_R:{_I:'#C2410C',_J:_L,_a:'NV'}},{_D:'mieru',_E:'Mieru',_H:_N,_G:_A3,_Y:['8080'],_K:'socks5 1080 / http 8080；LAN 开关默认关',_O:_BK,_M:_BK,_U:_A,_V:'socks5ListenLAN 默认 false，必须改成 true',_Z:_e,_Q:['mieru 的局域网开关默认是关的（false），不手动开就连不上','客户端配置里把 "socks5ListenLAN": false 改成 true（socks5 端口默认 1080）','要 HTTP 代理：设 "httpProxyPort": 8080，并把 "httpProxyListenLAN" 也改成 true','改完必须依次执行：mieru apply config client_config.json，然后 mieru stop，再 mieru start','⚠ 只改 json 文件不执行 apply 是不生效的','用 mieru describe config 确认改动真的写进去了','⚠ 这个软件的 LAN 开关是独立布尔项，不写在监听地址里，最容易漏'],_P:[_S,_W],_R:{_I:'#7E22CE',_J:_L,_a:'MI'}},{_D:_BL,_E:'ShadowQuic',_H:_N,_G:'1089',_Y:[_A3,'8080'],_K:'0-RTT QUIC；inbound 示例 1089',_O:'https://spongebob888.github.io/shadowquic/',_M:'https://github.com/spongebob888/shadowquic',_U:_A,_V:'inbound.bind-addr 写 0.0.0.0:1089',_Z:_e,_Q:['客户端配置在 inbound 段，type: socks','bind-addr 官方示例是 "127.0.0.1:1089"（只本机），改成 "0.0.0.0:1089"','1089 只是示例端口，可换成你习惯的（1080 / 8080 都行）','⚠ outbound 段才是指向服务器的部分，改错方向就完全不通','要认证：inbound 下加 users 列表（username / password）','⚠ 名字和 Shadowsocks 很像但不是同一个软件，别选混'],_P:[_S],_R:{_I:'#155E75',_J:_L,_a:'SQ'}},{_D:'bettbox',_E:'Bettbox',_H:_N,_G:_A2,_Y:[_AG,_AZ],_K:'Mihomo 内核；从 FlClash 早期版重构',_O:_BM,_M:_BM,_U:_A,_V:'设置 → 打开「Allow LAN access」（允许局域网访问）',_Z:_e,_Q:['打开 Bettbox → 「设置」→ 找到「Allow LAN access」并打开','同一处看「混合端口 / Mixed Port」，默认 7890（这里要填一样的）','⚠ Bettbox 默认只监听 127.0.0.1:7890，开关不开就只能本机用','开关打开后重启一次代理，让内核重新绑定到 0.0.0.0','确认方法：在终端执行 ss -tlnp | grep 7890，看到 *:7890 才对；显示 127.0.0.1:7890 就是没生效','也可以在配置 YAML 里直接写 allow-lan: true 和 bind-address: "0.0.0.0"（等价于界面开关）',_BN,'最后在 Windows 防火墙放行 Bettbox（专用+公用都勾上）'],_P:[_S,_W,_k],_R:{_I:'#14B8A6',_J:_L,_a:'BB'}},{_D:'zephyr',_E:'Zephyr',_H:_N,_G:_A2,_Y:[_AG,_AZ],_K:'Mihomo 内核；Tauri + Rust 写的 GUI',_O:_BO,_M:_BO,_U:_A,_V:"界面没这开关，得在配置里写 allow-lan: true + bind-address: '*'",_Z:'issue',_Q:['Zephyr 是 mihomo(Clash Meta) 内核的图形客户端，局域网共享本质上就是 mihomo 的 allow-lan','⚠ 但 Zephyr 界面里没有这个开关（功能清单里只有「端口配置」弹窗，只管端口不管 allow-lan）','所以：打开 Zephyr → 配置(Profiles) → 编辑当前正在用的那份 YAML',"在最外层（和 mixed-port 同一层）加两行：allow-lan: true 和 bind-address: '*'",'⚠ 只写 allow-lan 不写 bind-address，部分版本仍只监听 127.0.0.1，两行都要有','端口看同一份配置里的 mixed-port，默认 7890（这里要填一样的）','保存后回 Zephyr 重启内核；它会先跑 mihomo -t 预校验，配置写错会直接拒绝启动，不会默默失败','验证：终端执行 ss -tlnp | grep 7890，看到 *:7890 才对；显示 127.0.0.1:7890 就是没生效','⚠ 别把 external-controller（9090）当代理端口，那是 Web 面板 API，不是给浏览器用的',_BN],_P:[_S,_W,_k],_R:{_I:'#4338CA',_J:_L,_a:'ZP'}},{_D:'oblivion',_E:'Oblivion',_H:_N,_G:'8086',_Y:['8087'],_K:'Cloudflare WARP 客户端；sing-box 做 TUN',_O:_BP,_M:_BP,_U:_A,_V:'设置 → 打开「Share (LAN)」；并把代理模式设为「无 / none」',_Z:_e,_Q:['Oblivion 是 Cloudflare WARP 的桌面客户端（用 sing-box 做 TUN），本身带一个本地 socks5 代理','⚠ 关键前提：把「代理模式 / Proxy Mode」设成「无 / none」','  设成 System Proxy 时它只改系统设置，不保证对外监听；设成 none 它才会老老实实开一个本地代理端口','然后到设置里打开「Share (LAN)」（允许局域网访问）','端口默认 8086（这里就填 8086）；可在设置里自定义，自定义后两边要一致','⚠ 这个开关有历史 bug：早期 v0.4.5~v0.4.7 勾了仍只绑 127.0.0.1（官方 issue #142）','  若你勾了还是连不上，按官方回复的做法：先「恢复默认设置 / Reset」，再重新打开 Share (LAN)','验证：Windows 上执行 netstat -an | findstr 8086，看到 0.0.0.0:8086 才对；显示 127.0.0.1:8086 就是没生效','最后在 Windows 防火墙放行 Oblivion（专用+公用都勾上）','⚠ 别指望它给 HTTP 代理：它开的是 socks5，本程序协议选 SOCKS5 即可'],_P:[_S],_R:{_I:'#1E40AF',_J:_L,_a:'OB'}},{_D:_Av,_E:'gluetun (OpenVPN)',_H:_W,_G:'8888',_Y:['8388'],_K:'Docker 容器；把 OpenVPN/WireGuard 包成带 HTTP 代理的出口',_O:'https://github.com/qdm12/gluetun-wiki',_M:'https://github.com/qmcgaw/docker',_U:_A,_V:'加 -e HTTPPROXY=on 并发布 8888 端口，即可给局域网用',_Z:_e,_Q:['先认清：OpenVPN 官方客户端（openvpn-gui / OpenVPN Connect）是纯隧道，不开代理端口，NAS 用不了','要给 NAS/局域网用，正确做法是用 gluetun 容器把 OpenVPN 包一层，它自带 HTTP 代理','docker-compose.yml 里最关键两行：environment 加 HTTPPROXY=on，ports 加 "8888:8888/tcp"','再按你的机场/服务商填 OPENVPN_USER / OPENVPN_PASSWORD（或 VPN_TYPE=wireguard + 私钥）','⚠ 容器必须加 cap_add: - NET_ADMIN，否则 VPN 起不来','客户端（本程序）填 Docker 宿主机 IP:8888 —— 即 NAS 的局域网 IP:8888','要账号密码就加 HTTPPROXY_USER / HTTPPROXY_PASSWORD 两个环境变量','⚠ Chrome/浏览器不支持带认证的代理弹窗，需要认证时用 curl 或支持认证的客户端先验','验证：在别的机器执行 curl -x http://NAS的IP:8888 https://ipinfo.io/ip，出口 IP 应是 VPN 的','它也支持返回 SOCKS5：加 SHADOWSOCKS=on 并发布 8388/tcp 和 8388/udp','⚠ gluetun 的 8000 端口是控制 API，不是代理端口，别填错'],_P:[_W,_k,_S],_R:{_I:'#0E7490',_J:_L,_a:'GT'}},{_D:'ss',_E:'Shadowsocks',_H:_S,_G:_A3,_Y:['1081'],_K:'经典 socks5',_O:'https://shadowsocks.org/',_M:'https://github.com/shadowsocks/shadowsocks-windows',_U:_A,_V:'托盘右键 → 勾选「允许其他设备连接」',_Z:'unverified',_Q:['右键任务栏托盘的 Shadowsocks 小飞机图标','勾选「允许其他设备连接」（部分版本在「服务器」菜单下面）','端口在「服务器 → 编辑服务器」里看「本地端口」，默认 1080','⚠ 官方 README/Wiki 里没写这个菜单项，我未能从官方文档核实到，若你的版本没有这项请告诉我'],_P:[_S],_R:{_I:'#334155',_J:_L,_a:'SS'}},{_D:'v2raya',_E:'v2rayA',_H:_W,_G:'20171',_Y:['20172','20170'],_K:'Web 面板 + http 代理；也可装在本 NAS 上给容器用',_O:'https://v2raya.org/',_M:'https://github.com/v2rayA/v2rayA',_U:_A,_V:'设置 → 地址与端口：20171(HTTP) / 20170(SOCKS)',_Z:_e,_Q:['先分清两种情况：①v2rayA 装在别的电脑上 → 填那台电脑的 IP；②v2rayA 装在本 NAS 的 Docker 里 → 填本机地址','浏览器打开 http://电脑IP:2017 进 v2rayA 面板（这是管理页面，不是代理端口）','设置 → 「地址与端口」→ 找到「端口分享 / 入站端口」区域','确认这几个入站端口已启用：20170 SOCKS、20171 HTTP、20172 带分流HTTP','要让局域网设备连，监听地址需为 0.0.0.0（Docker 部署用 V2RAYA_ADDRESS=0.0.0.0:2017）','⚠ 若 v2rayA 就在本 NAS 上、要给别的容器用：容器里填 127.0.0.1 会指向容器自己，连不上','  正确写法是填 NAS 的局域网 IP（如 192.168.x.x:20171），或走 docker 网关 172.17.0.1:20171','  更省事的做法：把 v2rayA 容器和业务容器放进同一个自定义网络，直接填容器名:20171','⚠ 不要填 2017：那是 Web 面板，连上去只会打开网页，不是代理'],_P:[_W,_k],_R:{_I:'#059669',_J:_L,_a:'vA'}},{_D:_w,_E:'不走代理（直连）',_H:'',_G:'',_Y:[],_K:'清除 docker 代理',_O:'',_M:'',_U:_A,_V:'',_P:[],_R:{_I:'#94A3B8',_J:_L,_a:'—'}}]
_NODE_META={_As:('builtin','内置免费 WARP + Psiphon 配置，不用买节点；还会自动测速选最快节点'),'oblivion':('builtin','基于 Cloudflare WARP，自带免费网络，不用买节点'),_Av:('vpn','容器免费，但需要你自己的 OpenVPN/WireGuard 账号（通常付费）')}
for _p in PROXY_PRESETS:_mode,_hint=_NODE_META.get(_p[_D],('self',_BQ));_p['nodeMode']=_mode;_p['nodeHint']=_hint
_NO_UI={'singbox',_BH,'xray',_BI,'naive','mieru',_BL,_Av}
for _p in PROXY_PRESETS:_p['noUI']=_p[_D]in _NO_UI
BRAND_POOL=[{_I:_At,_J:_L},{_I:'#2563EB',_J:_L},{_I:'#0891B2',_J:_L},{_I:'#059669',_J:_L},{_I:'#65A30D',_J:_L},{_I:'#D97706',_J:_L},{_I:'#EA580C',_J:_L},{_I:'#DC2626',_J:_L},{_I:'#DB2777',_J:_L},{_I:'#9333EA',_J:_L},{_I:'#4F46E5',_J:_L},{_I:'#475569',_J:_L}]
def make_brand(name):
	'给软件名生成稳定徽标：取首字母缩写 + 稳定配色';A=(name or'?').strip();B=re.split('[\\s\\-_\\.]+',A)
	if len(B)>=2 and B[1]:D=(B[0][:1]+B[1][:1]).upper()
	else:D=A[:2].upper()if len(A)>=2 else A[:1].upper()
	C=0
	for F in A:C=C*131+ord(F)&4294967295
	E=BRAND_POOL[C%len(BRAND_POOL)];return{_I:E[_I],_J:E[_J],_a:D}
ALLOWED_LOGO_EXT=_AJ,'svg',_Aa,_AK,'jpeg','gif',_AL
MAX_LOGO_BYTES=2097152
def save_logo(pid,raw,ext_hint=''):
	'把上传的 base64 图片存到 logos/<id>.<ext>，返回 (ok, err)';O=b'<svg';N=b'\x00\x00\x01\x00';M=b'GIF89a';L=b'GIF87a';K=b'WEBP';J=b'RIFF';I=b'\xff\xd8\xff';H=b'\x89PNG\r\n\x1a\n';import base64 as P,binascii as Q;C=raw.strip();B=(ext_hint or'').strip().lower().lstrip('.')
	if C.startswith('data:'):
		D=re.match('^data:image/([a-zA-Z0-9.+-]+);base64,(.*)$',C,re.S)
		if not D:return _B,'图片格式不认识（需要 data:image/...;base64,）'
		R=D.group(1).lower();C=D.group(2);S={_AJ:_AJ,'svg+xml':'svg',_Aa:_Aa,'jpeg':_AK,_AK:_AK,'gif':'gif','vnd.microsoft.icon':_AL,'x-icon':_AL,'icon':_AL};B=B or S.get(R,'')
	try:A=P.b64decode(C,validate=_B)
	except(Q.Error,ValueError)as E:return _B,'图片解码失败：%s'%str(E)[:60]
	if not A:return _B,'图片内容为空'
	if len(A)>MAX_LOGO_BYTES:return _B,'图片太大（%d KB），请压到 2MB 内'%(len(A)//1024)
	if not B:
		if A[:8]==H:B=_AJ
		elif A[:3]==I:B=_AK
		elif A[:4]==J and A[8:12]==K:B=_Aa
		elif A[:6]in(L,M):B='gif'
		elif A[:4]==N:B=_AL
		elif O in A[:400].lower():B='svg'
	if B not in ALLOWED_LOGO_EXT:return _B,'不支持的图片类型，请用 png / svg / webp / jpg / gif / ico'
	T=A[:8]==H or A[:3]==I or A[:4]==J and A[8:12]==K or A[:6]in(L,M)or A[:4]==N or B=='svg'and O in A[:600].lower()
	if not T:return _B,'这不是有效的图片文件，请重新选择'
	LOGO_DIR.mkdir(parents=_A,exist_ok=_A)
	for F in ALLOWED_LOGO_EXT:
		G=LOGO_DIR/(_AM%(pid,F))
		if G.is_file()and F!=B:
			try:G.unlink()
			except Exception:0
	try:(LOGO_DIR/(_AM%(pid,B))).write_bytes(A)
	except Exception as E:return _B,'写文件失败：%s'%str(E)[:80]
	return _A,''
def _az_key(name):'A→Z 排序键：只留字母数字（全角已折成半角）后转小写。\n\n    "Clash-Party" / "Clash Party" / "clash party" 的键都是 "clashparty"，\n    这样连字符、空格、大小写都不会把同一族软件排散。\n    纯按 name 排序会出现 "Clash Verge Rev" 排到 "Clash for Windows" 前面的怪结果\n    （大写 V 的码位比小写 f 小），所以必须先归一化再比。\n    ';A=re.sub('[^0-9a-z]+','',_fold(name or'').lower());return A or'zzzz',name or''
def all_proxies(cfg):
	'预设 + 用户自定义，统一 A→Z；直连(none)固定压在最末。\n\n    自定义项仍排在预设之后（用户自己加的东西放最后，不跟系统清单混着排），\n    两类内部各自按软件名 A→Z。\n    ';J='自定义';E=(cfg.get(_c)or{}).get(_o)or[];E=sorted(E,key=lambda c:_az_key(c.get(_E)));C=[];G=[dict(A)for A in PROXY_PRESETS if A[_D]!=_w];G.sort(key=lambda p:_az_key(p.get(_E)));C.extend(G)
	for A in E:B={_D:A.get(_D)or'c_'+re.sub('\\W','',A.get(_E)or''),_E:A.get(_E)or J,_H:A.get(_H)or _N,_G:str(A.get(_G)or''),_Y:[],_K:J,_o:_A,_P:[str(A)for A in A.get(_P)or[]if str(A).strip()]or[A.get(_H)or _N],_U:_A,_V:(A.get(_V)or'').strip()or'确认软件里已允许局域网/其他设备连接（监听 0.0.0.0）',_Q:[str(A)for A in A.get(_Q)or[]if str(A).strip()],_Z:A.get(_Z)or _j,_O:A.get(_O)or'',_M:A.get(_M)or'',_R:A.get(_R)or make_brand(A.get(_E)or'')};C.append(B)
	for H in PROXY_PRESETS:
		if H[_D]==_w:C.append(dict(H))
	for B in C:
		B.setdefault('nodeMode','self');B.setdefault('nodeHint',_BQ)
		if B[_D]==_w:continue
		for F in ALLOWED_LOGO_EXT:
			D=LOGO_DIR/(_AM%(B[_D],F))
			if not D.is_file():D=BUILTIN_LOGO_DIR/(_AM%(B[_D],F))
			if D.is_file():
				try:I=int(D.stat().st_mtime)
				except Exception:I=0
				B[_AY]=_BA%(B[_D],F,I);break
	return C
@app.route('/api/proxy/detect')
def api_proxy_detect():'返回代理软件清单（预设 + 自定义）+ 用户「已安装」标记。\n\n    静态清单，不扫描客户机器、不读取任何安装路径。\n    两层结构：先多选自己装了哪几个（installed），再从其中单选切换（picked）。\n    ';A=load_cfg();B=A.get(_c)or{};return jsonify({_C:_A,_AB:all_proxies(A),_A0:B.get(_A0)or[],_m:B.get(_m)or'',_q:bool(B.get(_q,_A)),_A4:detect_backend(A),'blocklist':[{'key':A,'reason':B}for(A,B)in LAN_BLOCKLIST],_K:'先勾选你电脑上装了哪几个，之后在勾选结果里单选切换'})
@app.route('/api/proxy/installed',methods=[_g])
def api_proxy_installed():
	'保存「我装了哪几个」（多选）。body: {"ids":["hiddify","v2rayn"]}';D=request.get_json(force=_A,silent=_A)or{};E=D.get('ids')
	if E is _X:return jsonify({_C:_B,_F:'缺少 ids'}),200
	if not isinstance(E,list):return jsonify({_C:_B,_F:'ids 需为数组'}),200
	C=load_cfg();A=C.setdefault(_c,{});F={A[_D]for A in all_proxies(C)if A[_D]!=_w};B=[str(A)for A in E if str(A)in F];A[_A0]=B
	if _q in D:A[_q]=bool(D.get(_q))
	else:A[_q]=not bool(B)
	if A.get(_m)and A[_m]not in B:A[_m]=B[0]if B else''
	if A.get(_q)and not B:A[_m]=_w
	save_cfg(C);return jsonify({_C:_A,_A0:B,_m:A.get(_m)or'',_q:bool(A.get(_q)),_AB:all_proxies(C)})
@app.route('/api/proxy/custom',methods=[_g,'DELETE'])
def api_proxy_custom():
	'新增 / 删除自定义代理软件（保存在 config.json）\n\n    POST 支持上传 logo：\n      {"name":"迅游加速器","port":"8899","scheme":"http",\n       "logo":"data:image/png;base64,....", "logoExt":"png"}\n    logo 也可以直接传纯 base64（不带 data: 前缀）。\n    ';B=load_cfg();H=B.setdefault(_c,{});L=H.get(_o)or[];A=request.get_json(force=_A,silent=_A)or{}
	if request.method=='DELETE':
		C=(A.get(_D)or'').strip()
		if not C:return jsonify({_C:_B,_F:'缺少 id'}),200
		T=[A for A in L if A.get(_D)!=C]
		if len(T)==len(L):return jsonify({_C:_B,_F:'没有这个自定义项'}),200
		H[_o]=T;save_cfg(B)
		for b in ALLOWED_LOGO_EXT:
			U=LOGO_DIR/(_AM%(C,b))
			if U.is_file():
				try:U.unlink()
				except Exception:0
		return jsonify({_C:_A,_AB:all_proxies(B)})
	E=(A.get(_E)or'').strip();I=str(A.get(_G)or'').strip();J=(A.get(_H)or _N).strip().lower()
	if not E:return jsonify({_C:_B,_F:'请填写软件名'}),200
	K=_hit_exact(B,E)
	if K:
		M=K[_D];N=[str(A)for A in H.get(_A0)or[]]
		if M not in N:N.append(M)
		H[_A0]=N;H[_m]=M;save_cfg(B);P=I if I.isdigit()else'';V=str(K.get(_G)or'');return jsonify({_C:_A,'existing':_A,_D:M,_E:K.get(_E)or E,_o:bool(K.get(_o)),'defaultPort':V,'portMatched':not P or P==V,'givenPort':P,_A0:N,_AB:all_proxies(B),'message':'「'+(K.get(_E)or E)+'」已经在清单里了'}),200
	if not I.isdigit()or not 0<int(I)<65536:return jsonify({_C:_B,_F:'端口需为 1-65535 的数字'}),200
	if J not in(_N,_S,_W,_k):J=_N
	W=_S,_W,_k;X=A.get(_P);D=[]
	if isinstance(X,list):
		for c in X:
			Q=str(c).strip().lower()
			if Q in W and Q not in D:D.append(Q)
	if not D:D=[_S]if J.startswith(_S)else[J]
	D=[A for A in W if A in D];R=(A.get(_O)or'').strip();S=(A.get(_M)or'').strip()
	for(d,Y)in(('官网',R),('GitHub',S)):
		if Y and not re.match(_B8,Y,re.I):return jsonify({_C:_B,_F:d+'地址需以 http:// 或 https:// 开头'}),200
	O=A.get(_Q)
	if isinstance(O,str):F=[A.strip()for A in O.replace('\r\n','\n').split('\n')if A.strip()]
	elif isinstance(O,list):F=[str(A).strip()for A in O if str(A).strip()]
	else:F=[]
	F=[A[:400]for A in F[:20]];C='c_'+re.sub('[^0-9a-zA-Z\\u4e00-\\u9fa5]','',E).lower()or'c_1';G=next((A for A in L if A.get(_D)==C),_X)
	if G:
		G[_G]=I;G[_H]=J;G[_P]=D;G[_O]=R;G[_M]=S
		if F:G[_Q]=F
	else:L.append({_D:C,_E:E,_G:I,_H:J,_P:D,_O:R,_M:S,_Q:F,_R:make_brand(E)})
	H[_o]=L;save_cfg(B);Z='';a=A.get(_AY)or''
	if a:
		e,Z=save_logo(C,a,A.get('logoExt')or'')
		if not e:return jsonify({_C:_A,_D:C,'logoError':Z,_AB:all_proxies(B)}),200
	return jsonify({_C:_A,_D:C,_AB:all_proxies(B)})
@app.route('/api/proxy/logo',methods=[_g])
def api_proxy_logo():
	'给任意软件（含预设）单独上传 logo。\n\n    {"id":"hiddify","logo":"data:image/png;base64,..."}\n    ';B=request.get_json(force=_A,silent=_A)or{};A=(B.get(_D)or'').strip()
	if not A or not re.match('^[0-9a-zA-Z_\\u4e00-\\u9fa5\\-]+$',A):return jsonify({_C:_B,_F:'id 不合法'}),200
	C=B.get(_AY)or''
	if not C:return jsonify({_C:_B,_F:'没有收到图片'}),200
	D,E=save_logo(A,C,B.get('logoExt')or'')
	if not D:return jsonify({_C:_B,_F:E}),200
	return jsonify({_C:_A,_D:A,_AB:all_proxies(load_cfg())})
@app.route('/api/proxy/discover',methods=[_g])
def api_proxy_discover():
	'从 NAS 侧反向探测「你电脑上现在有哪些代理软件在跑」。\n\n    页面跑在 NAS 上，浏览器拿不到你电脑的已装软件清单（网页没有读注册表/目录的权限，\n    也不该有）。能做且不越界的是：NAS 和你电脑同处一个局域网，NAS 逐个试\n    清单里各软件的**默认代理端口**，通的就是正在运行、且已监听局域网的。\n\n    严格限定范围（避免变成端口扫描器）：\n      - 只试 PROXY_PRESETS 里写好的一两个默认端口，不扫端口段、不做全端口扫描\n      - 不读取、不上传你电脑上的任何文件 / 安装路径 / 进程列表\n      - host 必须由用户/页面给出（默认取发起请求的那台机器的 IP）\n\n    返回 {"ok":True, "host":..., "found":[{id,name,port,scheme,evidence}], "tried":N}\n    ';import socket as F;I=request.get_json(force=_A,silent=_A)or{};B=(I.get(_d)or'').strip()
	if not B:J=request.remote_addr or'';B=''if J in(_AH,'::1','')else J
	if not B:B=(request.host or'').split(_b)[0]
	if not B:return jsonify({_C:_B,_F:'拿不到你的电脑地址，请手动填写'}),200
	G=I.get(_BR)or{}
	if not isinstance(G,dict):G={}
	def M(port,timeout=.8):
		A=F.socket(F.AF_INET,F.SOCK_STREAM);A.settimeout(timeout)
		try:A.connect((B,int(port)));return _A
		except Exception:return _B
		finally:
			try:A.close()
			except Exception:0
	K=[];L=0;N=load_cfg()
	for A in all_proxies(N):
		if A.get(_D)==_w:continue
		if A.get(_U)is _B:continue
		D=[];E=str(G.get(A.get(_D),'')or'').strip()
		if E.isdigit():D.append(E)
		if str(A.get(_G)or'').isdigit():D.append(str(A.get(_G)))
		for H in A.get(_Y)or[]:
			if str(H).isdigit()and str(H)not in D:D.append(str(H))
		for C in D[:6]:
			L+=1
			if M(C):K.append({_D:A.get(_D),_E:A.get(_E),_G:C,_H:A.get(_H)or'',_x:bool(A.get(_x)),_o:bool(A.get(_o)),'portFromUser':C==E,'evidence':('你核对保存的端口 '+C if C==E else'预设端口 '+C)+' 能从 NAS 连上（说明正在运行且已允许局域网连接）'});break
	return jsonify({_C:_A,_d:B,'found':K,'tried':L,_K:'只探测了清单里各软件的默认端口，未做端口扫描，也未读取你电脑任何文件'})
@app.route('/api/proxy/testall',methods=[_g])
def api_proxy_testall():
	'一次把「你已勾选的几个软件」全测一遍，给出哪个能用、哪个不通。\n\n    body: {"host":"代理软件所在机器IP", "ids":["hiddify","karing",...],\n           "overrides":{"karing":"3066"}, "user":"hiddify","password":"..."}\n\n    和 /api/proxy/probe 的区别：probe 只测一个软件的端口；\n    这个会按每个软件**各自的**端口与认证分别真发一次代理请求，\n    这样「A 不通就换 B」时能一眼看出 B 到底通不通，而不是靠猜。\n    ';S='good';import socket as G;H=request.get_json(force=_A,silent=_A)or{};B=(H.get(_d)or'').strip()
	if not B:L=request.remote_addr or'';B=''if L in(_AH,'::1','')else L
	if not B:B=(request.host or'').split(_b)[0]
	I=H.get('ids')
	if not isinstance(I,list)or not I:return jsonify({_C:_B,_F:'缺少 ids（要测哪几个软件）'}),200
	J=H.get(_BR)or{}
	if not isinstance(J,dict):J={}
	M=load_cfg();T=M.get(_c)or{};U={A[_D]:A for A in all_proxies(M)if A.get(_D)!=_w};V=[_BS,_BT]
	def W(p,timeout=1.5):
		A=G.socket(G.AF_INET,G.SOCK_STREAM);A.settimeout(timeout);C=time.time()
		try:A.connect((B,int(p)));return _A,int((time.time()-C)*1000)
		except Exception:return _B,_X
		finally:
			try:A.close()
			except Exception:0
	def X(port,scheme,user,pwd):
		C=port;C=int(C);F=user+(_b+pwd if pwd else'')+'@'if user else'';E=(scheme or'').startswith(_Aw);G=_BU if E else'--proxy';H=_BV%(_N if E else _W,F,B,C);A=''
		for I in V:
			J=time.time()
			try:
				K=subprocess.run(['curl','-s','-o',_BW,'-m','10','-w',_BX,G,H,I],capture_output=_A,timeout=18);D=K.stdout.decode(_f,_s).strip();L=int((time.time()-J)*1000)
				if D in(_AI,'401','403','404'):return _A,D,L,''
				A='HTTP %s'%(D or'无响应')
			except subprocess.TimeoutExpired:A='超时'
			except Exception as M:A=str(M)[:40]
		return _B,'',_X,A
	F=[]
	for D in I[:12]:
		C=U.get(str(D))
		if not C:continue
		E=str(J.get(D)or C.get(_G)or'').strip()
		if not E.isdigit():F.append({_D:D,_E:C.get(_E),_G:E,_z:'noport',_C:_B,_AC:'没填端口'});continue
		Y=T.get(_x)or{};K=Y.get(D)or{};N=(K.get(_j)or'').strip();Z=K.get(_h)or K.get('pass')or'';O,a=W(E);A={_D:D,_E:C.get(_E),_G:E,_H:C.get(_H)or'',_Ax:O,'tcpMs':a,_C:_B,_A8:'','ms':_X,_AC:''}
		if not O:A[_z]='closed';A[_AC]='端口不通：软件没开「允许局域网连接」，或没在运行'
		else:
			P,Q,R,b=X(E,C.get(_H),N,Z);A[_C]=P
			if P:A[_z]=S;A[_A8]=Q;A['ms']=R;A[_AC]='可用（HTTP %s，%dms）'%(Q,R or 0)
			else:A[_z]='badproxy';A[_AC]='端口通但不能当代理：'+(b or'无响应')+('（可能需认证）'if not N else'')
		F.append(A)
	c=[A for A in F if A[_C]];return jsonify({_C:_A,_d:B,'results':F,S:[A[_D]for A in c],_K:'逐个软件真发一次代理请求（不是只看端口通不通）'})
@app.route('/api/proxy/probe',methods=[_g])
def api_proxy_probe():
	'从服务所在机器（NAS）侧验证【用户指定的少量端口】是否真的能当代理用。\n\n    只测用户点名的那一两个端口，不扫端口段、不读客户机器任何文件。\n\n    做三级判断，因为「TCP 通了」不代表「能当代理」：\n      1. reachable  —— TCP 能连上（说明端口绑了 0.0.0.0）\n      2. proxy_ok   —— 真发一次代理请求，能拿到目标站点响应\n      3. 失败原因   —— 需要认证 / 不是代理 / 只绑了 127.0.0.1\n    ';W='proxyMs';V='testUrl';P='proxyOk';C=request.get_json(force=_A,silent=_A)or{};B=(C.get(_d)or'').strip()
	if not B:Q=request.remote_addr or'';B=''if Q in(_AH,'::1','')else Q
	if not B:B=(request.host or'').split(_b)[0]
	I=C.get(_y)
	if isinstance(I,(str,int)):I=[I]
	G=[]
	for H in I or[]:
		J=str(H).strip()
		if J.isdigit()and 0<int(J)<65536:G.append(int(J))
	G=sorted(set(G))
	if not G:return jsonify({_C:_B,_F:'请提供要验证的端口，例如 {"ports":[12338]}'}),200
	K=(C.get(_H)or _N).strip().lower();D=(C.get(_j)or'').strip();E=C.get(_h)or''
	if E in('','（密码见连接设置）'):E=''
	if not D:X=load_cfg().get(_c)or{};Y=X.get(_x)or{};L=Y.get(C.get(_D)or'')or{};D=(L.get(_j)or'').strip();E=E or L.get(_h)or L.get('pass')or''
	Z=[_BS,_BT]
	def a(p):
		A=socket.socket(socket.AF_INET,socket.SOCK_STREAM);A.settimeout(1.5);C=time.time()
		try:A.connect((B,p));return _A,int((time.time()-C)*1000)
		except Exception:return _B,_X
		finally:
			try:A.close()
			except Exception:0
	def b(p):
		'真发一次代理请求。返回 (ok, code, url, ms, err)';F=''
		if D:F=D+(_b+E if E else'')+'@'
		H=_BU if K.startswith(_Aw)else'--proxy';I=_BV%(_N if K.startswith(_Aw)else _W,F,B,p);A=''
		for G in Z:
			J=time.time()
			try:
				L=subprocess.run(['curl','-s','-o',_BW,'-m','12','-w',_BX,H,I,G],capture_output=_A,timeout=20);C=L.stdout.decode(_f,_s).strip();M=int((time.time()-J)*1000)
				if C in(_AI,'401','403','404'):return _A,C,G,M,''
				A='HTTP %s'%(C or'无响应')
			except subprocess.TimeoutExpired:A='超时'
			except Exception as N:A=str(N)[:50]
		return _B,'','',_X,A
	F=[]
	for H in G:
		R,c=a(H);A={_G:H,_Ax:R,'ms':c,P:_B,_A8:'',V:'',_AA:''}
		if R:
			S,M,d,e,T=b(H);A[P]=S;A[_A8]=M;A[V]=d;A[W]=e
			if not S:
				A[_AA]=T
				if'000'in str(T)or'407'in str(M)or not M:A[_AC]='需要认证'if not D else'认证信息可能不对，或该端口不是 SOCKS 代理'
		else:A[_AC]='端口不通：软件未开「允许局域网连接」，或只绑了 127.0.0.1'
		F.append(A)
	N=[A[_G]for A in F if A[P]];U=[A[_G]for A in F if A[_Ax]]
	if N:O='可以用：端口 %s 已确认能拉镜像（HTTP %s，%dms）'%(','.join(map(str,N)),F[0].get(_A8)or _AI,F[0].get(W)or 0)
	elif U:O='端口通但不是可用代理（可能需要认证或协议不匹配）'
	else:O='端口不通：请在代理软件里打开「允许局域网连接」'
	return jsonify({_C:_A,_d:B,_H:K,'authenticated':bool(D),_y:F,'open':U,'usable':N,_K:O})
def open_browser():time.sleep(1.2);A=os.environ.get('NDM_HOST',_AH);B=os.environ.get(_Ad,'8760');webbrowser.open('http://%s:%s'%(_AH if A=='0.0.0.0'else A,B))
if __name__=='__main__':
	HOST=os.environ.get('NDM_HOST',_AH);PORT=int(os.environ.get(_Ad,'8760'));print('='*60);print('  DockerBuddy —— NAS Docker 管理助手');print('  本机访问： http://127.0.0.1:%d'%PORT)
	if HOST=='0.0.0.0':print('  局域网访问： http://<本机IP>:%d'%PORT)
	print('  按 Ctrl+C 停止');print('='*60)
	if os.environ.get('NDM_NO_BROWSER')!='1':threading.Thread(target=open_browser,daemon=_A).start()
	app.run(host=HOST,port=PORT,debug=_B,use_reloader=_B,threaded=_A)