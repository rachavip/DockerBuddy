#!/usr/bin/env python3
'\nDockerBuddy —— NAS Docker 管理助手\n\n两种运行方式，代码自动判别：\n  1. 部署在 NAS 上（推荐）：backend = local，直接本机执行 docker，无需账号密码\n  2. 跑在 Windows 本机：backend = ssh，通过 SSH 登录 NAS 执行\n\n启动：\n  python app.py                         # 本机模式，监听 127.0.0.1:8760\n  NDM_HOST=0.0.0.0 python app.py        # 局域网/部署模式\n'
_Az='%{http_code}'
_Ay='/dev/null'
_Ax='%s://%s%s:%d'
_Aw='--socks5-hostname'
_Av='https://registry-1.docker.io/v2/'
_Au='https://ghcr.io/v2/'
_At='只提供本地代理端口，节点/订阅需自己准备'
_As='https://github.com/bepass-org/oblivion-desktop'
_Ar='https://github.com/Juwan-Hwang/Zephyr'
_Aq='要密码就配 authentication（用户名:密码），并用 skip-auth-prefixes 放过本机 127.0.0.1/8'
_Ap='https://github.com/alonedan/Bettbox'
_Ao='shadowquic'
_An='https://github.com/enfein/mieru'
_Am='https://github.com/klzgrad/naiveproxy'
_Al='hysteria2'
_Ak='clashmeta'
_Aj='顶部菜单「程序(Program)」→「允许其他设备连接」'
_Ai='SwitchyOmega 是浏览器插件，只影响浏览器自身，系统其他程序用不到'
_Ah='Watt Toolkit（Steam++）只加速特定游戏/商店流量，不是通用代理'
_Ag='网易 UU 加速器是游戏加速专线，不提供标准 HTTP/SOCKS 代理端口'
_Af='迅游加速器是游戏加速专线，不提供标准 HTTP/SOCKS 代理端口'
_Ae='Private Internet Access 客户端走虚拟网卡，不开放标准代理端口'
_Ad='rootExists'
_Ac='docker.io'
_Ab='cat %s 2>/dev/null'
_Aa="sudo -S -p '' bash -c %s"
_AZ='reachable'
_AY='socks'
_AX='gluetun'
_AW='10808'
_AV='#7C3AED'
_AU='hiddify'
_AT='[a-z0-9]+'
_AS='localIp'
_AR='no-cache, must-revalidate'
_AQ='Cache-Control'
_AP='docker'
_AO='NDM_PORT'
_AN='check_total'
_AM='scan_at'
_AL='%s.%s'
_AK='webp'
_AJ='7897'
_AI='hostname'
_AH='/etc/systemd/system/docker.service.d/proxy.conf'
_AG='containers'
_AF='images'
_AE='proxyUsed'
_AD='check_done'
_AC='ico'
_AB='jpg'
_AA='path'
_A9='file'
_A8='127.0.0.1'
_A7='7891'
_A6='code'
_A5='check_error'
_A4='hint'
_A3='list'
_A2='build'
_A1='ignore'
_A0='local'
_z='checking'
_y='projects'
_x='backend'
_w='1080'
_v='7890'
_u='state'
_t='dir'
_s='installed'
_r='none'
_q='utf-8'
_o='auth'
_n='docker_root'
_m='verInfo'
_l='ver'
_k='custom'
_j='picked'
_i='POST'
_h=':'
_g='nas'
_f='https'
_e='user'
_d='host'
_c='password'
_b=None
_a='official'
_Z='proxy'
_Y='error'
_X='txt'
_W='lanVerified'
_V='alts'
_U='http'
_T='lanHint'
_S='lan'
_R='socks5'
_Q='brand'
_P='lanSteps'
_O='protos'
_N='gh'
_M='home'
_L='note'
_K='socks5h'
_J='#fff'
_I='fg'
_H='bg'
_G='scheme'
_F='port'
_E='ok'
_D='name'
_C=False
_B='id'
_A=True
import os,re,json,time,shutil,socket,threading,subprocess,webbrowser
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from flask import Flask,request,jsonify,send_from_directory
BASE=Path(__file__).parent
APP_VERSION='1.1'
VERSION_DATE='2026-12-13'
VERSION_NOTES='\n'.join(['升级命令默认走代理（直连拉不动，代理才通），可切「代理优先/只直连」','支持 Docker Compose 部署，镜像自动发布到 GHCR','镜像版本检测 · Docker项目与升级 · 代理与加速 · 连接设置'])
REPO_URL='https://github.com/rachavip/DockerBuddy'
UPDATE_URLS=['https://raw.githubusercontent.com/rachavip/DockerBuddy/main/VERSION','https://mirror.ghproxy.com/https://raw.githubusercontent.com/rachavip/DockerBuddy/main/VERSION','https://gh-proxy.com/https://raw.githubusercontent.com/rachavip/DockerBuddy/main/VERSION']
DATA_DIR=Path(os.environ.get('DATA_DIR')or str(BASE))
DATA_DIR.mkdir(parents=_A,exist_ok=_A)
CFG_FILE=DATA_DIR/'config.json'
LOGO_DIR=DATA_DIR/'logos'
app=Flask(__name__,static_folder=_b)
DEFAULT_DOCKER_ROOT=os.environ.get('DOCKER_ROOT','/opt/docker')
DEFAULT_CFG={_g:{_d:'','ip':'',_F:22,_e:'',_c:''},_n:DEFAULT_DOCKER_ROOT,_Z:{_G:_K,_d:'',_F:'12338',_e:'',_c:'',_j:'',_k:[],_s:[],_o:{}},'ui':{'orphans':_C,'prune':_C,'mode':'multi','net':_Z},_x:'auto'}
_cfg_lock=threading.Lock()
_state={_y:[],_AM:_b,_z:_C,_AD:0,_AN:0,_A5:'',_AE:''}
def load_cfg():
	A=json.loads(json.dumps(DEFAULT_CFG))
	if CFG_FILE.exists():
		try:
			D=json.loads(CFG_FILE.read_text(encoding=_q))
			for(B,C)in D.items():
				if isinstance(C,dict)and B in A:A[B].update(C)
				else:A[B]=C
		except Exception:0
	return A
def save_cfg(cfg):
	with _cfg_lock:CFG_FILE.write_text(json.dumps(cfg,ensure_ascii=_C,indent=2),encoding=_q)
def shell_quote(s):A="'";return A+s.replace(A,"'\\''")+A
def _which(name):A=shutil.which(name);return A or''
def get_local_ip():
	'取本机在局域网中的 IP（不实际发包）'
	try:A=socket.socket(socket.AF_INET,socket.SOCK_DGRAM);A.connect(('8.8.8.8',80));B=A.getsockname()[0];A.close();return B
	except Exception:return''
SERVER_PORT=int(os.environ.get(_AO,'8760'))
def detect_backend(cfg):
	'判断该走本机直连还是 SSH。\n\n    auto 模式规则：\n      - 本机有 docker 命令，且 docker_root 目录存在  → local\n      - 否则                                          → ssh\n    强制指定 backend=local / backend=ssh 时直接照办。\n    ';A=(cfg.get(_x)or'auto').strip().lower()
	if A in(_A0,'ssh'):return A
	B=cfg.get(_n)or''
	if _which(_AP)and B and os.path.isdir(B):return _A0
	return'ssh'
class LocalRunner:
	'本机直接执行（部署在 NAS 上时使用，无需 SSH 与凭据）'
	def __init__(A,cfg):A.cfg=cfg;A.host=socket.gethostname();A.kind=_A0;A.is_root=hasattr(os,'geteuid')and os.geteuid()==0
	def connect(A):return _A
	def close(A):0
	def run(D,cmd,timeout=60,sudo=_C):
		E=timeout;A=cmd;F=dict(os.environ);F.setdefault('LANG','C.UTF-8')
		if sudo and not D.is_root:
			G=D.cfg.get(_g,{}).get(_c)or''
			if G:A=_Aa%shell_quote(A);B=(G+'\n').encode()
			else:A='sudo -n bash -c %s'%shell_quote(A);B=b''
		else:B=b''
		try:C=subprocess.run(['bash','-lc',A],input=B,capture_output=_A,timeout=E,env=F);return C.stdout.decode(_q,_A1),C.stderr.decode(_q,_A1),C.returncode
		except subprocess.TimeoutExpired:return'','命令超时（%ds）'%E,124
class SSHRunner:
	'通过 SSH 远程执行（本机运行、管理远程 NAS 时使用）';kind='ssh'
	def __init__(A,cfg):B=cfg;A.cfg=B;A.cli=_b;A._lock=threading.Lock();A.host=(B[_g].get('ip')or B[_g].get(_d)or'').strip()
	def connect(B):
		import paramiko as E;A=B.cfg[_g];C=(A.get('ip')or'').strip()or(A.get(_d)or'').strip()
		if not C:raise RuntimeError('未填写 NAS 地址')
		if not A.get(_e):raise RuntimeError('未填写 NAS 账号')
		B.host=C;D=E.SSHClient();D.set_missing_host_key_policy(E.AutoAddPolicy());D.connect(C,port=int(A.get(_F)or 22),username=A[_e],password=A.get(_c)or'',timeout=12,banner_timeout=12,auth_timeout=12,allow_agent=_C,look_for_keys=_C);B.cli=D;return _A
	def close(A):
		if A.cli:
			try:A.cli.close()
			except Exception:0
			A.cli=_b
	def run(A,cmd,timeout=60,sudo=_C):
		D=timeout
		with A._lock:
			if not A.cli:A.connect()
			if sudo:
				F=A.cfg[_g].get(_c)or'';G=_Aa%shell_quote(cmd);B,C,E=A.cli.exec_command(G,timeout=D)
				try:B.write(F+'\n');B.flush()
				except Exception:0
			else:B,C,E=A.cli.exec_command(cmd,timeout=D)
			H=C.read().decode(_q,_A1);I=E.read().decode(_q,_A1);J=C.channel.recv_exit_status();return H,I,J
def make_runner(cfg):A=cfg;return LocalRunner(A)if detect_backend(A)==_A0 else SSHRunner(A)
RE_IMAGE=re.compile('^\\s*image:\\s*[\\"\']?([^\\s\\"\'#]+)',re.M)
RE_BUILD=re.compile('^\\s*build\\s*:',re.M)
RE_CTN=re.compile('^\\s*container_name:\\s*[\\"\']?([^\\s\\"\'#]+)',re.M)
def detect_compose_files(nas,root):
	'列出 root 下含 compose 文件的项目目录';G='ls -1 %s 2>/dev/null';B=root;C,H,I=nas.run(G%shell_quote(B),timeout=30)
	if I!=0 and not C.strip():raise RuntimeError('无法读取目录 %s：%s'%(B,H.strip()[:200]))
	J=[A.strip()for A in C.splitlines()if A.strip()];D=[]
	for E in J:
		F=B.rstrip('/')+'/'+E;K,L,L=nas.run(G%shell_quote(F),timeout=15);M=[A.strip()for A in K.splitlines()if A.strip()];A=[A for A in M if re.match('^(docker-)?compose\\.(ya?ml)$',A,re.I)]
		if not A:continue
		A.sort(key=lambda x:(0 if x.lower()=='docker-compose.yml'else 1,x));D.append({_D:E,_t:F,_A9:A[0],'files':A})
	return D
def read_compose_meta(nas,path):
	'读取 compose 的镜像与构建信息';A,D,B=nas.run(_Ab%shell_quote(path),timeout=20)
	if B!=0:return{_AF:[],_A2:_C,_AG:[]}
	C=RE_IMAGE.findall(A);return{_AF:C,_A2:bool(RE_BUILD.search(A)),_AG:RE_CTN.findall(A)}
def detect_container_states(nas):
	'读所有容器状态与所属 compose 目录';C='{{.Names}}\\t{{.Image}}\\t{{.State}}\\t{{.Label "com.docker.compose.project.working_dir"}}';D,E,F=nas.run("docker ps -a --format '%s'"%C,timeout=30)
	if F!=0:raise RuntimeError('docker ps 失败：%s'%E.strip()[:200])
	B=[]
	for G in D.splitlines():
		A=G.split('\t')
		if len(A)<3:continue
		B.append({_D:A[0].strip(),'image':A[1].strip(),_u:A[2].strip(),_t:A[3].strip()if len(A)>3 else''})
	return B
def scan_all(cfg):
	'完整扫描：目录 → compose → 容器状态';B=make_runner(cfg)
	try:
		K=cfg.get(_n)or DEFAULT_DOCKER_ROOT;L=detect_compose_files(B,K);M=detect_container_states(B);D={}
		for E in M:
			F=E[_t]
			if not F:continue
			H=D.get(F);I={'running':0,'restarting':1,'created':2,'exited':3,'paused':4}
			if H is _b or I.get(E[_u],9)<I.get(H,9):D[F]=E[_u]
		J=[]
		for A in L:G=read_compose_meta(B,A[_t]+'/'+A[_A9]);C=G[_AF];N=D.get(A[_t],'absent');J.append({_D:A[_D],_AA:A[_t]+'/'+A[_A9],_t:A[_t],_A9:A[_A9],'img':C[0]if C else'','imgCount':len(C),_AF:C,_A2:G[_A2],_AG:G[_AG],_u:N,_l:'unknown',_m:''})
		return J
	finally:B.close()
def read_docker_proxy(nas):
	'从 docker info 读出守护进程当前代理，返回 (proxy_url, no_proxy)。\n\n    docker info 里 URL 常被脱敏成 xxxxx:xxxxx，所以优先读 systemd drop-in 原文。\n    ';I='no proxy';C,D='',''
	for J in(_AH,'/etc/systemd/system/docker.service.d/http-proxy.conf'):
		E,H,K=nas.run(_Ab%shell_quote(J),timeout=10)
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
		if _h not in F:continue
		B,A=F.split(_h,1);B,A=B.strip().lower(),A.strip()
		if A and'xxxxx'in A:continue
		if _Z in B and I not in B and not C:C=A
		elif I in B and not D:D=A
	return C,D
PROXY_REQUIRED_HOSTS=_Ac,'registry-1.docker.io','index.docker.io','auth.docker.io','quay.io','registry.k8s.io','ghcr.io/x','mcr.microsoft.com','nvcr.io','registry.gitlab.com'
DIRECT_PREFERRED_HOSTS='ghcr.io','docker.1ms.run','dockerproxy.net'
def image_host(img):
	'从镜像名取仓库域名；无域名视为 Docker Hub';A=img.split('/',1)[0]
	if'.'in A or _h in A or A=='localhost':return A
	return _Ac
def _probe_digest(nas,img,env_prefix,timeout=30):
	'跑一次 buildx imagetools，返回顶层 digest（失败返回空串）';A=timeout;C,D,D=nas.run('%stimeout %d docker buildx imagetools inspect %s 2>&1'%(env_prefix,max(A-5,10),shell_quote(img)),timeout=A)
	for E in C.splitlines():
		B=E.strip()
		if B.startswith('Digest:'):return B.split(_h,1)[1].strip()
	return''
def check_versions(cfg,projects):
	'逐项检测镜像版本：本地 digest vs 远端 digest\n\n    代理策略（对每个镜像独立决策，并在失败时自动回退）：\n      - Docker Hub / quay / mcr 等：先走代理，失败则直连再试\n      - ghcr.io 等：先直连（实测更快），失败则走代理再试\n    ';H=projects;B=make_runner(cfg);D=cfg.get(_Z)or{};N=D.get(_G)or _K;O=D.get(_o)or{};E=O.get(D.get(_j)or'')or{};I=''
	if E.get(_e):J=E.get(_c)or E.get('pass')or'';I=E[_e]+(_h+J if J else'')+'@'
	K=D.get(_d)or'';L=str(D.get(_F)or'');A='%s://%s%s:%s'%(N,I,K,L)if K and L else'';_state[_z]=_A;_state[_AN]=len(H);_state[_AD]=0;_state[_A5]=''
	try:
		B.connect()
		if not A:
			F,U=read_docker_proxy(B)
			if F and'xxxxx'not in F:A=F
		_state[_AE]=A;M='HTTPS_PROXY=%s HTTP_PROXY=%s '%(shell_quote(A),shell_quote(A))if A else'';G='';P=threading.Lock()
		def C():
			with P:_state[_AD]+=1
		def Q(p):
			'检测单个项目，异常不影响其他项目';Q='timeout';P='nolocal';O='fixed';I='direct'
			try:
				D=p.get('img')or''
				if not D or p.get(_A2):p[_l]=O if p.get(_A2)else P;p[_m]='本地构建'if p.get(_A2)else'无镜像名';return C()
				J=D.rsplit(_h,1)[-1]if _h in D.rsplit('/',1)[-1]else''
				if J.lower()not in('latest','master','main','beta','stable','edge','dev','nightly'):p[_l]=O;p[_m]=J or'无 tag';return C()
				K,R,R=B.run("docker image inspect --format '{{index .RepoDigests 0}}' %s 2>/dev/null"%shell_quote(D),timeout=20);E=''
				if'@'in K:E=K.strip().split('@',1)[1].strip()
				if not E:p[_l]=P;p[_m]='本地未拉取';return C()
				S=image_host(D)
				if S in DIRECT_PREFERRED_HOSTS or not A:
					H=[(I,G)]
					if A:H.append((_Z,M))
				else:H=[(_Z,M),(I,G)]if A else[(I,G)]
				F,L='',''
				for(N,T)in H:
					if N==_Z and not A:continue
					F=_probe_digest(B,D,T,timeout=28)
					if F:L=N;break
				if not F:p[_l]=Q;p[_m]='直连/代理均不通'if A else'查询失败';return C()
				p['via']=L
				if F==E:p[_l]='current';p[_m]=E[:19]
				else:p[_l]='outdated';p[_m]=E[:12]+' → '+F[:12]
				return C()
			except Exception as U:p[_l]=Q;p[_m]='异常：'+str(U)[:40];return C()
		R=6 if getattr(B,'kind','')==_A0 else 2
		with ThreadPoolExecutor(max_workers=R)as S:list(S.map(Q,H))
		return _A
	except Exception as T:_state[_A5]=str(T);raise
	finally:_state[_z]=_C;B.close()
@app.route('/')
def index():A=send_from_directory(str(BASE),'index.html');A.headers[_AQ]=_AR;return A
@app.route('/logos/<path:fn>')
def logo_file(fn):
	'代理软件 logo：图片放在 app 同级 logos/ 目录；带版本号，替换即刻生效'
	if not LOGO_DIR.is_dir():return'',404
	A=send_from_directory(str(LOGO_DIR),fn,max_age=0);A.headers[_AQ]=_AR;return A
@app.route('/favicon.png')
def favicon_file():'站点图标：DockerBuddy 品牌图（裁剪版）';return send_from_directory(str(BASE),'favicon.png',max_age=3600)
@app.route('/logo.png')
def brand_logo():'品牌完整 logo（含文字），README / GitHub 头像同源';return send_from_directory(str(BASE),'logo.png',max_age=3600)
@app.route('/banner.jpg')
def banner_file():'页面顶部条幅背景图（no-cache：换图刷新即生效，不占缓存）';A=send_from_directory(str(BASE),'banner.jpg',max_age=0);A.headers[_AQ]=_AR;return A
@app.route('/header-logo.png')
def header_logo():'页头标题旁的 logo（用户提供的小图，256x256）';return send_from_directory(str(BASE),'header-logo.png',max_age=3600)
@app.route('/api/config',methods=['GET',_i])
def api_config():
	H='hasPassword'
	if request.method=='GET':A=load_cfg();B=json.loads(json.dumps(A));B['version']=APP_VERSION;B['version_note']=VERSION_NOTES;B['version_date']=VERSION_DATE;B['repo_url']=REPO_URL;B[_g][H]=bool(A[_g].get(_c));B[_Z][H]=bool(A[_Z].get(_c));B[_Z][_o]=A[_Z].get(_o)or{};B[_g][_c]='';B[_Z][_c]=A[_Z].get(_c)or'';G=detect_backend(A);B['runtime']={_x:G,'kind':'本机直连（已部署在 NAS）'if G==_A0 else'SSH 远程连接',_AI:socket.gethostname(),_AS:get_local_ip(),'serverPort':SERVER_PORT,'needCredentials':G=='ssh','dockerFound':bool(_which(_AP)),_Ad:os.path.isdir(A.get(_n)or'')};return jsonify(B)
	E=request.get_json(force=_A)or{};A=load_cfg();I={_Z:(_d,_F,_e),_g:(_d,'ip',_e),_n:('',)}
	for C in(_g,_Z,'ui',_n,_x):
		if C not in E:continue
		if isinstance(E[C],dict):
			J=I.get(C,())
			for(F,D)in E[C].items():
				if F in(H,):continue
				if F==_c and D=='':continue
				if F in J and isinstance(D,str)and D.strip()=='':continue
				A[C][F]=D
		else:
			D=E[C]
			if C==_n and isinstance(D,str)and D.strip()=='':continue
			A[C]=D
	save_cfg(A);return jsonify({_E:_A})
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
				E=urllib.request.Request(D,headers={'User-Agent':'DockerBuddy/'+APP_VERSION})
				with urllib.request.urlopen(E,timeout=8)as F:A=F.read().decode(_q,_A1).strip()
				if A and B(A)!=():break
			except Exception as G:C=str(G)
		if not A or B(A)==():raise ValueError(C or'所有更新源均不可达')
		return jsonify({_E:_A,'latest':A,'up_to_date':B(A)<=B(APP_VERSION)})
	except Exception as H:return jsonify({_E:_C,_Y:str(H)})
@app.route('/api/detect')
def api_detect():
	'自动识别本机 / NAS 地址与执行后端';H='flyos';D='nasIp';C='nasHost';E=load_cfg();F=detect_backend(E);A={_AS:get_local_ip(),C:'',D:'',_AI:'',_x:F}
	if F==_A0:A[C]=socket.gethostname();A[D]=A[_AS];A[_AI]=socket.gethostname();A[_L]='服务已部署在 NAS 本机，直接本地执行 docker';return jsonify(A)
	B=(E[_g].get(_d)or H).strip();A[C]=B
	for G in[B,B+'.local',H]:
		try:A[D]=socket.gethostbyname(G);A[_AI]=G;break
		except Exception:continue
	return jsonify(A)
@app.route('/api/test')
def api_test():
	'测试执行通道与 docker 可用性';C=load_cfg();A=make_runner(C)
	try:D=time.time();A.connect();E=int((time.time()-D)*1000);N,B,F=A.run('docker ps -q 2>&1 | head -1',timeout=20);G=F==0;H,B,B=A.run('docker compose version --short 2>/dev/null',timeout=15);I,B,B=A.run('id -nG 2>/dev/null || id -Gn',timeout=10);J=_AP in I.split();K,B,B=A.run('ls -d %s 2>/dev/null'%shell_quote(C.get(_n)),timeout=15);L=bool(K.strip());return jsonify({_E:_A,'connMs':E,_x:A.kind,'dockerOk':G,'composeVersion':H.strip(),'inDockerGroup':J,_Ad:L,'root':C.get(_n)})
	except Exception as M:return jsonify({_E:_C,_Y:str(M)}),200
	finally:A.close()
@app.route('/api/scan',methods=[_i])
def api_scan():
	D=load_cfg()
	try:
		E=time.time();B=scan_all(D)
		with _cfg_lock:C={A[_AA]:(A.get(_l),A.get(_m))for A in _state[_y]}
		for A in B:
			if A[_AA]in C and C[A[_AA]][0]:A[_l],A[_m]=C[A[_AA]]
		_state[_y]=B;_state[_AM]=time.time();return jsonify({_E:_A,_y:B,'count':len(B),'ms':int((time.time()-E)*1000)})
	except Exception as F:return jsonify({_E:_C,_Y:str(F)}),200
@app.route('/api/projects')
def api_projects():return jsonify({_E:_A,_y:_state[_y],'scanAt':_state[_AM],_z:_state[_z],'done':_state[_AD],'total':_state[_AN],_Y:_state.get(_A5,''),_AE:_state.get(_AE,'')})
@app.route('/api/check',methods=[_i])
def api_check():
	'启动版本检测（后台线程）'
	if _state[_z]:return jsonify({_E:_C,_Y:'检测正在进行中'}),200
	D=load_cfg();E=request.get_json(force=_A,silent=_A)or{};B=E.get('names');C=_state[_y]
	if B:A=[A for A in C if A[_D]in B]
	else:A=C
	if not A:return jsonify({_E:_C,_Y:'没有可检测的项目，请先扫描'}),200
	def F():
		try:check_versions(D,A)
		except Exception as B:_state[_z]=_C;_state[_A5]=str(B)
	_state[_A5]='';G=threading.Thread(target=F,daemon=_A);G.start();return jsonify({_E:_A,'total':len(A)})
@app.route('/api/proxy/status')
def api_proxy_status():
	'读 NAS 上 docker 的代理配置';E=load_cfg();A=make_runner(E)
	try:A.connect();F,B,B=A.run("docker info 2>/dev/null | grep -iE 'HTTP Proxy|HTTPS Proxy|No Proxy'",timeout=25);C=[A.strip()for A in F.splitlines()if A.strip()];G=_AH;D,B,J=A.run('sudo -n cat %s 2>/dev/null || echo NOACCESS'%G,timeout=15);H='NOACCESS'not in D and D.strip();return jsonify({_E:_A,_Z:C,'configured':bool(C),'confExists':bool(H)})
	except Exception as I:return jsonify({_E:_C,_Y:str(I)}),200
	finally:A.close()
@app.route('/api/proxy/apply',methods=[_i])
def api_proxy_apply():
	C=request.get_json(force=_A)or{};E=load_cfg();A=C.get('url')
	if not A:return jsonify({_E:_C,_Y:'缺少代理地址'}),200
	F=C.get('noProxy')or'localhost,127.0.0.1,192.168.0.0/16';G=_AH;H='mkdir -p /etc/systemd/system/docker.service.d && printf \'[Service]\\nEnvironment="HTTP_PROXY=%s"\\nEnvironment="HTTPS_PROXY=%s"\\nEnvironment="NO_PROXY=%s"\\n\' > %s && systemctl daemon-reload && systemctl restart docker && sleep 2 && docker info 2>/dev/null | grep -iE \'HTTP Proxy|HTTPS Proxy\''%(A,A,F,G);B=make_runner(E)
	try:B.connect();I,J,D=B.run(H,timeout=180,sudo=_A);return jsonify({_E:D==0,'out':I,'err':J,_A6:D})
	except Exception as K:return jsonify({_E:_C,_Y:str(K)}),200
	finally:B.close()
@app.route('/api/proxy/off',methods=[_i])
def api_proxy_off():
	A=_AH;C="cp %s %s.bak 2>/dev/null; rm -f %s; systemctl daemon-reload && systemctl restart docker && sleep 2 && docker info 2>/dev/null | grep -iE 'HTTP Proxy|HTTPS Proxy' || echo 'PROXY_OFF'"%(A,A,A);D=load_cfg();B=make_runner(D)
	try:B.connect();E,F,G=B.run(C,timeout=180,sudo=_A);return jsonify({_E:G==0,'out':E,'err':F})
	except Exception as H:return jsonify({_E:_C,_Y:str(H)}),200
	finally:B.close()
@app.route('/api/shutdown',methods=[_i])
def api_shutdown():
	A=request.environ.get('werkzeug.server.shutdown')
	if A:A()
	return jsonify({_E:_A})
LAN_BLOCKLIST=[('proxifier','Proxifier 是客户端规则转发工具，它按规则把本机流量转给上游代理，自己不对外提供代理端口，NAS 连不进去'),('tun2socks','Tun2Socks 是把 TUN 流量转给上游的转发器，不是代理服务器，不能被 NAS 连入'),('sockscap','SocksCap 是客户端挂钩工具，只作用于本机进程，不对外提供代理端口'),('proxychains','ProxyChains 是 Linux 下的命令行转发器，只接管被它启动的进程，不监听端口'),('netch','Netch 是客户端转发工具，按规则转发本机流量，不对外提供可连入的代理端口'),('proxycap','ProxyCap 是客户端规则转发工具，不对外提供代理服务端口'),('expressvpn','ExpressVPN 等商业 VPN 客户端走虚拟网卡改路由，不开放 HTTP/SOCKS 代理端口'),('nordvpn','NordVPN 客户端走虚拟网卡，不开放标准代理端口给局域网'),('surfshark','Surfshark 客户端走虚拟网卡，不开放标准代理端口给局域网'),('cyberghost','CyberGhost 客户端走虚拟网卡，不开放标准代理端口给局域网'),('pia',_Ae),('privateinternetaccess',_Ae),('windscribe','Windscribe 客户端走虚拟网卡（需额外开「代理」功能才行）'),('openvpn','OpenVPN 官方客户端是纯 VPN 隧道，不开 HTTP/SOCKS 代理端口。要共享给局域网请改用清单里的「gluetun (OpenVPN)」容器方案'),('wireguard','WireGuard 是 VPN 隧道，不是 HTTP/SOCKS 代理。要用它请走清单里的「gluetun (OpenVPN)」，同一容器也支持 WireGuard'),('softether','SoftEther VPN 是 VPN 隧道，不是 HTTP/SOCKS 代理'),('迅游',_Af),('xunyou',_Af),('uu加速',_Ag),('网易uu',_Ag),('雷神加速','雷神加速器是游戏加速专线，不提供标准 HTTP/SOCKS 代理端口'),('奇游','奇游加速器是游戏加速专线，不提供标准 HTTP/SOCKS 代理端口'),('熊猫加速','熊猫加速器是游戏加速专线，不提供标准 HTTP/SOCKS 代理端口'),('海豚加速','海豚加速器是游戏加速专线，不提供标准 HTTP/SOCKS 代理端口'),('watt toolkit',_Ah),('steam++',_Ah),('switchyomega',_Ai),('proxy switchy',_Ai)]
_ZW=' \t\xa0\u3000-_./\\()（）[]【】{}·、,，。:：;；+&'
_ZW_TABLE={ord(A):_b for A in _ZW}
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
	if not A or not B:return _C
	if A==B:return _A
	D=len(A)<4 and re.fullmatch(_AT,A)is not _b
	if D:return A in name_tokens(C)
	return A in B
def check_lan_blocked(name):
	'判断软件名是否命中「不支持局域网代理」黑名单。\n\n    返回 (blocked: bool, key: str, reason: str)。\n    匹配大小写不敏感、全角半角等同、忽略空格/横线等分隔符。\n    '
	for(A,B)in LAN_BLOCKLIST:
		if norm_name_hit(A,name):return _A,A,B
	return _C,'',''
def _name_similar(nn,pn,raw_name,raw_target):
	'返回相似度分数，0 表示不相关。';B=nn;A=pn
	if not B or not A:return 0
	if B==A:return 3000+len(A)
	C=len(B)<4 and re.fullmatch(_AT,B)is not _b
	if C:
		if B in name_tokens(raw_target):return 2000+len(B)
	elif len(B)>=3 and B in A:return 2000+len(B)
	D=len(A)<4 and re.fullmatch(_AT,A)is not _b
	if D:
		if A in name_tokens(raw_name):return 1000+len(A)
	elif len(A)>=3 and A in B:return 1000+len(A)
	return 0
def _hit_exact(cfg,name):
	'只在「归一化后完全相等」时返回已有条目，用于黑名单前的白名单放行。\n\n    与 find_existing_proxy 的区别：那个会做模糊包含（"Clash Verge" ⊂ "Clash Verge Rev"），\n    对「添加」是好事，但拿来给黑名单放行会误伤 —— 用户填 "OpenVPN" 会被模糊匹配到\n    "gluetun (OpenVPN)" 而被放行。所以这里只认严格同名。\n    ';B=norm_name(name)
	if not B:return
	for A in all_proxies(cfg):
		if A.get(_B)==_r:continue
		if norm_name(A.get(_D))==B:return A
def find_existing_proxy(cfg,name):
	'在预设 + 自定义里找同名软件，返回 all_proxies() 里的那一条；找不到返回 None。\n\n    多条命中时取分数最高者（完全相等 > 用户填的更具体 > 库里的更具体）。\n    ';B=norm_name(name)
	if not B:return
	C,D=_b,0
	for A in all_proxies(cfg):
		if A.get(_B)==_r:continue
		E=A.get(_D)or'';F=_name_similar(B,norm_name(E),name,E)
		if F>D:C,D=A,F
	return C
PROXY_PRESETS=[{_B:_AU,_D:'Hiddify',_G:_K,_F:'12338',_V:['12334','12335','12336','12337','12339'],_L:'mixed 端口，HTTP/SOCKS5 同一端口',_M:'https://hiddify.com/',_N:'https://github.com/hiddify/hiddify-app',_S:_A,_T:'设置 → 入站 → 局域网共享：开「安全 VPN 共享」',_W:_e,_P:['设置 → 入站：确认「服务模式」是「仅代理服务」','同一页往下找「局域网共享」，打开「安全 VPN 共享」总开关','「共享端口」填 12338（与这里默认端口一致；改了这里也要改成一样）','下面的「代理密钥」就是密码：点右侧眼睛图标显示，把它填到「连接设置 → 密码」','「其他端口 → 本地直连端口」12337 是给本机直连用的，不是给NAS连的，别填这个','最后在 Windows 防火墙里放行 Hiddify（专用+公用都勾上）'],_o:_A,_e:_AU,'authHint':'Hiddify 的局域网共享必须带「代理密钥」，在 设置 → 入站 → 局域网共享 → 代理密钥 里看',_O:[_R,_U,_f],_Q:{_H:_AV,_I:_J,_X:'H'}},{_B:'clashparty',_D:'Clash Party',_G:_K,_F:_v,_V:[_A7,_AJ],_L:'原 Mihomo Party；mihomo 内核 GUI，混合端口',_M:'https://clash.party/',_N:'https://github.com/mihomo-party-org/clash-party',_S:_A,_T:'设置 → 打开「允许局域网连接」(allow-lan)',_W:_a,_P:['打开 Clash Party → 「设置」','打开「允许局域网连接」(Allow LAN)','同一页看「混合端口」，常见默认 7890（老版本可能是 7897），以界面显示为准','保存后重启内核；报端口被占用就换一个端口，两边同步改','最后在 Windows 防火墙放行 Clash Party'],_O:[_R,_U,_f],_Q:{_H:'#EA580C',_I:_J,_X:'CP'}},{_B:'clashverge',_D:'Clash Verge Rev',_G:_K,_F:_AJ,_V:[_v,'7898'],_L:'mixed-port 默认 7897',_M:'https://clash-verge-rev.github.io/',_N:'https://github.com/clash-verge-rev/clash-verge-rev',_S:_A,_T:'设置 → 允许局域网连接(allow-lan) 打开',_W:_a,_P:['打开 Clash Verge Rev → 「设置」','打开「局域网连接」(Allow LAN)；旁边网络小图标点开能看到本机各网卡 IP','同栏「端口设置」里看「混合代理端口」，默认 7897（这里要填一样的）','⚠ 启动时若 7897 被占用，Verge 会临时换端口跑，但设置里显示不变；这时要看「端口设置」窗口里的当前运行端口，别只看设置的 7897','allow-lan 由客户端接管，改订阅 YAML 不生效，必须在设置页改'],_O:[_R,_U,_f],_Q:{_H:'#2563EB',_I:_J,_X:'CV'}},{_B:'karing',_D:'Karing',_G:_K,_F:'3067',_V:['3066','3065'],_L:'混合端口，socks/http/https 都支持',_M:'https://karing.app/',_N:'',_S:_A,_T:'设置 → 关新手模式 → 网络共享 → 允许其他主机接入',_W:_a,_P:['设置 → 先关闭「新手模式」（不关会隐藏高级项，也不生效）','设置 → 「网络共享」→ 打开「允许其他主机接入」','顺手在「网络接口」记下本机 IP（如 192.168.1.110）','设置 → 「端口」看当前开放端口：基于规则 3067 / 全代理 3066 / 全直连 3065','Windows 防火墙 → 允许应用通过 → 把 karing 的「专用」和「公用」都勾上','⚠ 若连不上就先清空 karing 相关防火墙规则再重新建'],_O:[_R,_U,_f],_Q:{_H:'#0D9488',_I:_J,_X:'KA'}},{_B:'flclash',_D:'FlClash',_G:_K,_F:_v,_V:[_A7],_L:'mixed-port',_M:'',_N:'https://github.com/chen08209/FlClash',_S:_A,_T:'工具 → 常规 → 打开「局域网代理」',_W:_a,_P:['打开 FlClash，确认已连接（有可用配置）','「工具」→「常规」→ 打开「局域网代理」开关','「工具」→「端口」看「混合端口」，默认 7890（改了这里要填一样的）','要密码就开「工具 → 常规 → 本地代理认证」，再点「账户/密码」看凭据','最后在 Windows 防火墙放行 FlClash'],_O:[_R,_U,_f],_Q:{_H:'#0EA5E9',_I:_J,_X:'FC'}},{_B:'v2rayn',_D:'v2rayN',_G:_K,_F:_AW,_V:['10809',_w],_L:'默认 socks 10808',_M:'',_N:'https://github.com/2dust/v2rayN',_S:_A,_T:'参数设置 → 勾选「允许来自局域网的连接」',_W:_a,_P:['「设置 → 参数设置」→ 第一个标签「Core: 基础设置」','勾上「允许来自局域网的连接」','下方「为局域网开启新的端口」一般不用勾：不勾时本地混合端口直接对局域网开放（默认 10808）','勾了的话会另开一个专用局域网端口（=本地端口+2，默认 10810），并可用「认证用户名/密码」','最准的是主界面底部状态栏「局域网」后面显示的那个端口号；没开显示 none','最后在 Windows 防火墙「允许应用通过」里把 v2rayN 和核心程序（xray.exe）都勾上专用+公用'],_O:[_R,_U],_Q:{_H:'#16A34A',_I:_J,_X:'vN'}},{_B:'onexray',_D:'OneXray',_G:_K,_F:'11024',_V:['11025',_AW],_L:'Xray 内核；10808 只给本机，局域网用 11024',_M:'https://onexray.com/',_N:'https://github.com/YuanDevTeam/OneXray',_S:_A,_T:'Xray → 局域网代理共享：开共享，端口 11024',_W:_a,_P:['打开 Xray → 「局域网代理共享」','打开「启用共享」，端口填 11024（1024–65535 内任选，改这里端口要同步改）','要密码就在「认证」里打开「要求认证」并填用户名密码，两种协议共用同一组凭据','保存后必须从 OneXray 里重启一次 VPN 才生效（只保存不重启不生效）','⚠ 不要填 10808：那是本机回环专用，NAS 连不进来'],_O:[_R,_U],_Q:{_H:'#65A30D',_I:_J,_X:'OX'}},{_B:'cfw',_D:'Clash for Windows',_G:_K,_F:_v,_V:[_A7],_L:'已停更，仓库已删除','stale':_A,_M:'',_N:'',_S:_A,_T:'General → Allow LAN 打开（项目已停更，能用但没人维护）',_W:_a,_P:['左侧「General（常规）」页','打开「Allow LAN」开关','同页看「Mixed Port」，默认 7890（这里要填一样的）','⚠ 项目已停更、GitHub 仓库已删除，只能靠旧文档 + 界面，建议换 Clash Verge Rev'],_O:[_R,_U,_f],_Q:{_H:'#D97706',_I:_J,_X:'CW'}},{_B:'nekoray',_D:'Nekoray / NekoBox',_G:_K,_F:'2080',_V:['2081'],_L:'已停止维护','stale':_A,_M:'https://matsuridayo.github.io/',_N:'https://github.com/MatsuriDayo/nekoray',_S:_A,_T:'程序(Program) → 允许其他设备连接',_W:'issue',_P:[_Aj,'该项打开后自动监听 0.0.0.0:2080（mixed 端口，SOCKS5/HTTP 同口）','端口若不同：首选项 → 基本设置 →「mixed 监听端口」看实际值','⚠ 这个开关在「程序」菜单里，不在「设置」里，很多人找不到'],_O:[_R,_U],_Q:{_H:'#DB2777',_I:_J,_X:'NK'}},{_B:'throne',_D:'Throne',_G:_K,_F:'2080',_L:'Nekoray 的续作（2025-07 改名）；sing-box 内核，混合端口 2080，节点自备',_M:'https://throneproj.github.io/',_N:'https://github.com/throneproj/Throne',_S:_A,_T:'程序(Program) → 允许其他设备连接，再重启正在运行的配置档',_W:_a,_P:[_Aj,'再重启正在运行的配置档（官方原文：restart the running profile）','状态栏显示 Mixed: 192.168.x.x:2080，NAS 就填这个地址和端口','Windows 防火墙弹窗时放行 ThroneCore（或「允许应用通过防火墙」里手动加）','其他设备设 SOCKS5 或 HTTP 代理，填上面的局域网地址 + 2080','混合端口默认 2080；可在 设置 → 基本设置 → 连接 → 本地代理 改监听地址/端口'],_O:[_R,_U],_Q:{_H:_AV,_I:_J,_X:'TH'}},{_B:'singbox',_D:'sing-box',_G:_K,_F:'2080',_V:[_w,_v],_L:'视配置而定',_M:'https://sing-box.sagernet.org/',_N:'https://github.com/SagerNet/sing-box',_S:_A,_T:'配置里 inbound 的 listen 写成 0.0.0.0（不是 127.0.0.1）',_W:_a,_P:['sing-box 是内核，没有图形开关，只能改配置文件','找到 inbound 段，把 "listen": "127.0.0.1" 改成 "listen": "0.0.0.0"','同一段的 "port" 就是这里要填的端口（示例 2080，以你配置为准）','改完重启 sing-box 服务','⚠ 若用图形客户端（如 sing-box for Android/SFA）请在该客户端的设置里开「允许局域网」'],_O:[_R,_U,_f],_Q:{_H:'#4F46E5',_I:_J,_X:'SB'}},{_B:_Ak,_D:'mihomo（原 Clash.Meta）',_G:_K,_F:_v,_V:[_A7,'7892'],_L:'Clash.Meta 已改名 mihomo，同一内核不是两个软件；mixed 端口 7890',_M:'https://wiki.metacubex.one/',_N:'https://github.com/MetaCubeX/mihomo',_S:_A,_T:"配置写 allow-lan: true + bind-address: '*'",_W:_a,_P:['Clash.Meta 现在叫 mihomo，配置写法完全没变，旧教程照用',"配置文件里加两行：allow-lan: true 和 bind-address: '*'",'⚠ 只写 allow-lan 不写 bind-address 时，部分版本仍只监听 127.0.0.1，两行都要有','同一份配置里看 mixed-port（默认 7890）；只开 socks 就是 socks-port，只开 http 是 port','改完重启 mihomo 进程/服务','验证：启动日志出现 Mixed(http+socks) proxy listening at: [::]:7890 才算对；显示 127.0.0.1 就是只本机','⚠ 别把 external-controller（9090）当代理端口，那是 Web 面板 API'],_O:[_R,_U,_f],_Q:{_H:'#0F766E',_I:_J,_X:'MH'}},{_B:'xray',_D:'Xray',_G:_K,_F:_AW,_V:['10809',_w],_L:'Xray-core 内核；10808 socks / 10809 http',_M:'https://xtls.github.io/',_N:'https://github.com/XTLS/Xray-core',_S:_A,_T:'inbound 的 listen 写 0.0.0.0（官方默认就是）',_W:_a,_P:['Xray-core 是内核，没有界面，只能改 config.json','找 inbounds 里你要用的那段，确认 "listen": "0.0.0.0"（官方默认值就是 0.0.0.0）','⚠ 写成 127.0.0.1 就只有本机能连；这是最常见的连不上原因','同一段的 "port" 是要填的端口：v2rayN 习惯 socks 10808、http 10809','协议看 "protocol": "socks" 或 "http"；socks 那段要有 "auth": "noauth" 才免密','改完重启 xray 进程','⚠ 若你用的外壳是 v2rayN / OneXray，别直接改它的 config.json（会被覆盖），去外壳设置里开「允许来自局域网」'],_O:[_R,_U],_Q:{_H:'#1D4ED8',_I:_J,_X:'XR'}},{_B:_Al,_D:'Hysteria2',_G:_K,_F:_w,_V:['8080'],_L:'Hysteria 项目的最新版（v2，原 v1 已移除）；QUIC 协议，socks5 1080 / http 8080',_M:'https://hysteria.network/',_N:'https://github.com/apernet/hysteria',_S:_A,_T:'客户端 socks5.listen 改 0.0.0.0:1080',_W:_a,_P:['客户端配置里 socks5 段的 listen 默认是 127.0.0.1:1080，只有本机能连','改成 0.0.0.0:1080','2.4.1 起支持同端口同时跑 socks5 和 http：把 http 段的 listen 也写成 0.0.0.0:1080','想分开就把 http.listen 写成 0.0.0.0:8080','要认证：在 socks5 / http 段里加 username 和 password','⚠ 别和 TUN 模式的 tcpTProxy / udpTProxy 搞混，那些不是给别的机器连的代理端口'],_O:[_R,_U],_Q:{_H:'#9F1239',_I:_J,_X:'H2'}},{_B:'naive',_D:'NaiveProxy',_G:_K,_F:_w,_V:[],_L:'默认就监听 0.0.0.0；不支持密码认证',_M:_Am,_N:_Am,_S:_A,_T:'listen 默认已是 socks://0.0.0.0:1080，可直接用',_W:_a,_P:['配置文件 config.json 里的 listen 同时决定「协议」和「监听地址」','官方默认值就是 "socks://0.0.0.0:1080" —— 已经是全网卡监听，不用改就能用','想用 HTTP 代理就写 "http://0.0.0.0:1080"（协议和端口都在 listen 里定，同一端口只能二选一）','⚠ 写成 127.0.0.1 就只有本机能连，NAS 连不进来','改完重启 naive 进程','⚠ naive 的 socks 入口不支持用户名密码认证，别指望在这里填账号'],_O:[_R,_U],_Q:{_H:'#C2410C',_I:_J,_X:'NV'}},{_B:'mieru',_D:'Mieru',_G:_K,_F:_w,_V:['8080'],_L:'socks5 1080 / http 8080；LAN 开关默认关',_M:_An,_N:_An,_S:_A,_T:'socks5ListenLAN 默认 false，必须改成 true',_W:_a,_P:['mieru 的局域网开关默认是关的（false），不手动开就连不上','客户端配置里把 "socks5ListenLAN": false 改成 true（socks5 端口默认 1080）','要 HTTP 代理：设 "httpProxyPort": 8080，并把 "httpProxyListenLAN" 也改成 true','改完必须依次执行：mieru apply config client_config.json，然后 mieru stop，再 mieru start','⚠ 只改 json 文件不执行 apply 是不生效的','用 mieru describe config 确认改动真的写进去了','⚠ 这个软件的 LAN 开关是独立布尔项，不写在监听地址里，最容易漏'],_O:[_R,_U],_Q:{_H:'#7E22CE',_I:_J,_X:'MI'}},{_B:_Ao,_D:'ShadowQuic',_G:_K,_F:'1089',_V:[_w,'8080'],_L:'0-RTT QUIC；inbound 示例 1089',_M:'https://spongebob888.github.io/shadowquic/',_N:'https://github.com/spongebob888/shadowquic',_S:_A,_T:'inbound.bind-addr 写 0.0.0.0:1089',_W:_a,_P:['客户端配置在 inbound 段，type: socks','bind-addr 官方示例是 "127.0.0.1:1089"（只本机），改成 "0.0.0.0:1089"','1089 只是示例端口，可换成你习惯的（1080 / 8080 都行）','⚠ outbound 段才是指向服务器的部分，改错方向就完全不通','要认证：inbound 下加 users 列表（username / password）','⚠ 名字和 Shadowsocks 很像但不是同一个软件，别选混'],_O:[_R],_Q:{_H:'#155E75',_I:_J,_X:'SQ'}},{_B:'bettbox',_D:'Bettbox',_G:_K,_F:_v,_V:[_A7,_AJ],_L:'Mihomo 内核；从 FlClash 早期版重构',_M:_Ap,_N:_Ap,_S:_A,_T:'设置 → 打开「Allow LAN access」（允许局域网访问）',_W:_a,_P:['打开 Bettbox → 「设置」→ 找到「Allow LAN access」并打开','同一处看「混合端口 / Mixed Port」，默认 7890（这里要填一样的）','⚠ Bettbox 默认只监听 127.0.0.1:7890，开关不开就只能本机用','开关打开后重启一次代理，让内核重新绑定到 0.0.0.0','确认方法：在终端执行 ss -tlnp | grep 7890，看到 *:7890 才对；显示 127.0.0.1:7890 就是没生效','也可以在配置 YAML 里直接写 allow-lan: true 和 bind-address: "0.0.0.0"（等价于界面开关）',_Aq,'最后在 Windows 防火墙放行 Bettbox（专用+公用都勾上）'],_O:[_R,_U,_f],_Q:{_H:'#14B8A6',_I:_J,_X:'BB'}},{_B:'zephyr',_D:'Zephyr',_G:_K,_F:_v,_V:[_A7,_AJ],_L:'Mihomo 内核；Tauri + Rust 写的 GUI',_M:_Ar,_N:_Ar,_S:_A,_T:"界面没这开关，得在配置里写 allow-lan: true + bind-address: '*'",_W:'issue',_P:['Zephyr 是 mihomo(Clash Meta) 内核的图形客户端，局域网共享本质上就是 mihomo 的 allow-lan','⚠ 但 Zephyr 界面里没有这个开关（功能清单里只有「端口配置」弹窗，只管端口不管 allow-lan）','所以：打开 Zephyr → 配置(Profiles) → 编辑当前正在用的那份 YAML',"在最外层（和 mixed-port 同一层）加两行：allow-lan: true 和 bind-address: '*'",'⚠ 只写 allow-lan 不写 bind-address，部分版本仍只监听 127.0.0.1，两行都要有','端口看同一份配置里的 mixed-port，默认 7890（这里要填一样的）','保存后回 Zephyr 重启内核；它会先跑 mihomo -t 预校验，配置写错会直接拒绝启动，不会默默失败','验证：终端执行 ss -tlnp | grep 7890，看到 *:7890 才对；显示 127.0.0.1:7890 就是没生效','⚠ 别把 external-controller（9090）当代理端口，那是 Web 面板 API，不是给浏览器用的',_Aq],_O:[_R,_U,_f],_Q:{_H:'#4338CA',_I:_J,_X:'ZP'}},{_B:'oblivion',_D:'Oblivion',_G:_K,_F:'8086',_V:['8087'],_L:'Cloudflare WARP 客户端；sing-box 做 TUN',_M:_As,_N:_As,_S:_A,_T:'设置 → 打开「Share (LAN)」；并把代理模式设为「无 / none」',_W:_a,_P:['Oblivion 是 Cloudflare WARP 的桌面客户端（用 sing-box 做 TUN），本身带一个本地 socks5 代理','⚠ 关键前提：把「代理模式 / Proxy Mode」设成「无 / none」','  设成 System Proxy 时它只改系统设置，不保证对外监听；设成 none 它才会老老实实开一个本地代理端口','然后到设置里打开「Share (LAN)」（允许局域网访问）','端口默认 8086（这里就填 8086）；可在设置里自定义，自定义后两边要一致','⚠ 这个开关有历史 bug：早期 v0.4.5~v0.4.7 勾了仍只绑 127.0.0.1（官方 issue #142）','  若你勾了还是连不上，按官方回复的做法：先「恢复默认设置 / Reset」，再重新打开 Share (LAN)','验证：Windows 上执行 netstat -an | findstr 8086，看到 0.0.0.0:8086 才对；显示 127.0.0.1:8086 就是没生效','最后在 Windows 防火墙放行 Oblivion（专用+公用都勾上）','⚠ 别指望它给 HTTP 代理：它开的是 socks5，本程序协议选 SOCKS5 即可'],_O:[_R],_Q:{_H:'#1E40AF',_I:_J,_X:'OB'}},{_B:_AX,_D:'gluetun (OpenVPN)',_G:_U,_F:'8888',_V:['8388'],_L:'Docker 容器；把 OpenVPN/WireGuard 包成带 HTTP 代理的出口',_M:'https://github.com/qdm12/gluetun-wiki',_N:'https://github.com/qmcgaw/docker',_S:_A,_T:'加 -e HTTPPROXY=on 并发布 8888 端口，即可给局域网用',_W:_a,_P:['先认清：OpenVPN 官方客户端（openvpn-gui / OpenVPN Connect）是纯隧道，不开代理端口，NAS 用不了','要给 NAS/局域网用，正确做法是用 gluetun 容器把 OpenVPN 包一层，它自带 HTTP 代理','docker-compose.yml 里最关键两行：environment 加 HTTPPROXY=on，ports 加 "8888:8888/tcp"','再按你的机场/服务商填 OPENVPN_USER / OPENVPN_PASSWORD（或 VPN_TYPE=wireguard + 私钥）','⚠ 容器必须加 cap_add: - NET_ADMIN，否则 VPN 起不来','客户端（本程序）填 Docker 宿主机 IP:8888 —— 即 NAS 的局域网 IP:8888','要账号密码就加 HTTPPROXY_USER / HTTPPROXY_PASSWORD 两个环境变量','⚠ Chrome/浏览器不支持带认证的代理弹窗，需要认证时用 curl 或支持认证的客户端先验','验证：在别的机器执行 curl -x http://NAS的IP:8888 https://ipinfo.io/ip，出口 IP 应是 VPN 的','它也支持返回 SOCKS5：加 SHADOWSOCKS=on 并发布 8388/tcp 和 8388/udp','⚠ gluetun 的 8000 端口是控制 API，不是代理端口，别填错'],_O:[_U,_f,_R],_Q:{_H:'#0E7490',_I:_J,_X:'GT'}},{_B:'ss',_D:'Shadowsocks',_G:_R,_F:_w,_V:['1081'],_L:'经典 socks5',_M:'https://shadowsocks.org/',_N:'https://github.com/shadowsocks/shadowsocks-windows',_S:_A,_T:'托盘右键 → 勾选「允许其他设备连接」',_W:'unverified',_P:['右键任务栏托盘的 Shadowsocks 小飞机图标','勾选「允许其他设备连接」（部分版本在「服务器」菜单下面）','端口在「服务器 → 编辑服务器」里看「本地端口」，默认 1080','⚠ 官方 README/Wiki 里没写这个菜单项，我未能从官方文档核实到，若你的版本没有这项请告诉我'],_O:[_R],_Q:{_H:'#334155',_I:_J,_X:'SS'}},{_B:'v2raya',_D:'v2rayA',_G:_U,_F:'20171',_V:['20172','20170'],_L:'Web 面板 + http 代理；也可装在本 NAS 上给容器用',_M:'https://v2raya.org/',_N:'https://github.com/v2rayA/v2rayA',_S:_A,_T:'设置 → 地址与端口：20171(HTTP) / 20170(SOCKS)',_W:_a,_P:['先分清两种情况：①v2rayA 装在别的电脑上 → 填那台电脑的 IP；②v2rayA 装在本 NAS 的 Docker 里 → 填本机地址','浏览器打开 http://电脑IP:2017 进 v2rayA 面板（这是管理页面，不是代理端口）','设置 → 「地址与端口」→ 找到「端口分享 / 入站端口」区域','确认这几个入站端口已启用：20170 SOCKS、20171 HTTP、20172 带分流HTTP','要让局域网设备连，监听地址需为 0.0.0.0（Docker 部署用 V2RAYA_ADDRESS=0.0.0.0:2017）','⚠ 若 v2rayA 就在本 NAS 上、要给别的容器用：容器里填 127.0.0.1 会指向容器自己，连不上','  正确写法是填 NAS 的局域网 IP（如 192.168.x.x:20171），或走 docker 网关 172.17.0.1:20171','  更省事的做法：把 v2rayA 容器和业务容器放进同一个自定义网络，直接填容器名:20171','⚠ 不要填 2017：那是 Web 面板，连上去只会打开网页，不是代理'],_O:[_U,_f],_Q:{_H:'#059669',_I:_J,_X:'vA'}},{_B:_r,_D:'不走代理（直连）',_G:'',_F:'',_V:[],_L:'清除 docker 代理',_M:'',_N:'',_S:_A,_T:'',_O:[],_Q:{_H:'#94A3B8',_I:_J,_X:'—'}}]
_NODE_META={_AU:('builtin','内置免费 WARP + Psiphon 配置，不用买节点；还会自动测速选最快节点'),'oblivion':('builtin','基于 Cloudflare WARP，自带免费网络，不用买节点'),_AX:('vpn','容器免费，但需要你自己的 OpenVPN/WireGuard 账号（通常付费）')}
for _p in PROXY_PRESETS:_mode,_hint=_NODE_META.get(_p[_B],('self',_At));_p['nodeMode']=_mode;_p['nodeHint']=_hint
_NO_UI={'singbox',_Ak,'xray',_Al,'naive','mieru',_Ao,_AX}
for _p in PROXY_PRESETS:_p['noUI']=_p[_B]in _NO_UI
BRAND_POOL=[{_H:_AV,_I:_J},{_H:'#2563EB',_I:_J},{_H:'#0891B2',_I:_J},{_H:'#059669',_I:_J},{_H:'#65A30D',_I:_J},{_H:'#D97706',_I:_J},{_H:'#EA580C',_I:_J},{_H:'#DC2626',_I:_J},{_H:'#DB2777',_I:_J},{_H:'#9333EA',_I:_J},{_H:'#4F46E5',_I:_J},{_H:'#475569',_I:_J}]
def make_brand(name):
	'给软件名生成稳定徽标：取首字母缩写 + 稳定配色';A=(name or'?').strip();B=re.split('[\\s\\-_\\.]+',A)
	if len(B)>=2 and B[1]:D=(B[0][:1]+B[1][:1]).upper()
	else:D=A[:2].upper()if len(A)>=2 else A[:1].upper()
	C=0
	for F in A:C=C*131+ord(F)&4294967295
	E=BRAND_POOL[C%len(BRAND_POOL)];return{_H:E[_H],_I:E[_I],_X:D}
ALLOWED_LOGO_EXT='png','svg',_AK,_AB,'jpeg','gif',_AC
MAX_LOGO_BYTES=2097152
def save_logo(pid,raw,ext_hint=''):
	'把上传的 base64 图片存到 logos/<id>.<ext>，返回 (ok, err)';O=b'<svg';N=b'\x00\x00\x01\x00';M=b'GIF89a';L=b'GIF87a';K=b'WEBP';J=b'RIFF';I=b'\xff\xd8\xff';H=b'\x89PNG\r\n\x1a\n';import base64 as P,binascii as Q;C=raw.strip();B=(ext_hint or'').strip().lower().lstrip('.')
	if C.startswith('data:'):
		D=re.match('^data:image/([a-zA-Z0-9.+-]+);base64,(.*)$',C,re.S)
		if not D:return _C,'图片格式不认识（需要 data:image/...;base64,）'
		R=D.group(1).lower();C=D.group(2);S={'png':'png','svg+xml':'svg',_AK:_AK,'jpeg':_AB,_AB:_AB,'gif':'gif','vnd.microsoft.icon':_AC,'x-icon':_AC,'icon':_AC};B=B or S.get(R,'')
	try:A=P.b64decode(C,validate=_C)
	except(Q.Error,ValueError)as E:return _C,'图片解码失败：%s'%str(E)[:60]
	if not A:return _C,'图片内容为空'
	if len(A)>MAX_LOGO_BYTES:return _C,'图片太大（%d KB），请压到 2MB 内'%(len(A)//1024)
	if not B:
		if A[:8]==H:B='png'
		elif A[:3]==I:B=_AB
		elif A[:4]==J and A[8:12]==K:B=_AK
		elif A[:6]in(L,M):B='gif'
		elif A[:4]==N:B=_AC
		elif O in A[:400].lower():B='svg'
	if B not in ALLOWED_LOGO_EXT:return _C,'不支持的图片类型，请用 png / svg / webp / jpg / gif / ico'
	T=A[:8]==H or A[:3]==I or A[:4]==J and A[8:12]==K or A[:6]in(L,M)or A[:4]==N or B=='svg'and O in A[:600].lower()
	if not T:return _C,'这不是有效的图片文件，请重新选择'
	LOGO_DIR.mkdir(parents=_A,exist_ok=_A)
	for F in ALLOWED_LOGO_EXT:
		G=LOGO_DIR/(_AL%(pid,F))
		if G.is_file()and F!=B:
			try:G.unlink()
			except Exception:0
	try:(LOGO_DIR/(_AL%(pid,B))).write_bytes(A)
	except Exception as E:return _C,'写文件失败：%s'%str(E)[:80]
	return _A,''
def _az_key(name):'A→Z 排序键：只留字母数字（全角已折成半角）后转小写。\n\n    "Clash-Party" / "Clash Party" / "clash party" 的键都是 "clashparty"，\n    这样连字符、空格、大小写都不会把同一族软件排散。\n    纯按 name 排序会出现 "Clash Verge Rev" 排到 "Clash for Windows" 前面的怪结果\n    （大写 V 的码位比小写 f 小），所以必须先归一化再比。\n    ';A=re.sub('[^0-9a-z]+','',_fold(name or'').lower());return A or'zzzz',name or''
def all_proxies(cfg):
	'预设 + 用户自定义，统一 A→Z；直连(none)固定压在最末。\n\n    自定义项仍排在预设之后（用户自己加的东西放最后，不跟系统清单混着排），\n    两类内部各自按软件名 A→Z。\n    ';J='自定义';D=(cfg.get(_Z)or{}).get(_k)or[];D=sorted(D,key=lambda c:_az_key(c.get(_D)));C=[];E=[dict(A)for A in PROXY_PRESETS if A[_B]!=_r];E.sort(key=lambda p:_az_key(p.get(_D)));C.extend(E)
	for A in D:B={_B:A.get(_B)or'c_'+re.sub('\\W','',A.get(_D)or''),_D:A.get(_D)or J,_G:A.get(_G)or _K,_F:str(A.get(_F)or''),_V:[],_L:J,_k:_A,_O:[str(A)for A in A.get(_O)or[]if str(A).strip()]or[A.get(_G)or _K],_S:_A,_T:(A.get(_T)or'').strip()or'确认软件里已允许局域网/其他设备连接（监听 0.0.0.0）',_P:[str(A)for A in A.get(_P)or[]if str(A).strip()],_W:A.get(_W)or _e,_M:A.get(_M)or'',_N:A.get(_N)or'',_Q:A.get(_Q)or make_brand(A.get(_D)or'')};C.append(B)
	for F in PROXY_PRESETS:
		if F[_B]==_r:C.append(dict(F))
	for B in C:
		B.setdefault('nodeMode','self');B.setdefault('nodeHint',_At)
		if B[_B]==_r:continue
		for G in ALLOWED_LOGO_EXT:
			H=LOGO_DIR/(_AL%(B[_B],G))
			if H.is_file():
				try:I=int(H.stat().st_mtime)
				except Exception:I=0
				B['logo']='/logos/%s.%s?v=%d'%(B[_B],G,I);break
	return C
@app.route('/api/proxy/detect')
def api_proxy_detect():'返回代理软件清单（预设 + 自定义）+ 用户「已安装」标记。\n\n    静态清单，不扫描客户机器、不读取任何安装路径。\n    两层结构：先多选自己装了哪几个（installed），再从其中单选切换（picked）。\n    ';A=load_cfg();B=A.get(_Z)or{};return jsonify({_E:_A,_A3:all_proxies(A),_s:B.get(_s)or[],_j:B.get(_j)or'',_x:detect_backend(A),'blocklist':[{'key':A,'reason':B}for(A,B)in LAN_BLOCKLIST],_L:'先勾选你电脑上装了哪几个，之后在勾选结果里单选切换'})
@app.route('/api/proxy/installed',methods=[_i])
def api_proxy_installed():
	'保存「我装了哪几个」（多选）。body: {"ids":["hiddify","v2rayn"]}';E=request.get_json(force=_A,silent=_A)or{};D=E.get('ids')
	if D is _b:return jsonify({_E:_C,_Y:'缺少 ids'}),200
	if not isinstance(D,list):return jsonify({_E:_C,_Y:'ids 需为数组'}),200
	C=load_cfg();A=C.setdefault(_Z,{});F={A[_B]for A in all_proxies(C)if A[_B]!=_r};B=[str(A)for A in D if str(A)in F];A[_s]=B
	if A.get(_j)and A[_j]not in B:A[_j]=B[0]if B else''
	save_cfg(C);return jsonify({_E:_A,_s:B,_j:A.get(_j)or'',_A3:all_proxies(C)})
@app.route('/api/proxy/custom',methods=[_i,'DELETE'])
def api_proxy_custom():
	'新增 / 删除自定义代理软件（保存在 config.json）\n\n    POST 支持上传 logo：\n      {"name":"迅游加速器","port":"8899","scheme":"http",\n       "logo":"data:image/png;base64,....", "logoExt":"png"}\n    logo 也可以直接传纯 base64（不带 data: 前缀）。\n    ';B=load_cfg();H=B.setdefault(_Z,{});L=H.get(_k)or[];A=request.get_json(force=_A,silent=_A)or{}
	if request.method=='DELETE':
		C=(A.get(_B)or'').strip()
		if not C:return jsonify({_E:_C,_Y:'缺少 id'}),200
		T=[A for A in L if A.get(_B)!=C]
		if len(T)==len(L):return jsonify({_E:_C,_Y:'没有这个自定义项'}),200
		H[_k]=T;save_cfg(B)
		for b in ALLOWED_LOGO_EXT:
			U=LOGO_DIR/(_AL%(C,b))
			if U.is_file():
				try:U.unlink()
				except Exception:0
		return jsonify({_E:_A,_A3:all_proxies(B)})
	E=(A.get(_D)or'').strip();I=str(A.get(_F)or'').strip();J=(A.get(_G)or _K).strip().lower()
	if not E:return jsonify({_E:_C,_Y:'请填写软件名'}),200
	K=_hit_exact(B,E)
	if K:
		M=K[_B];N=[str(A)for A in H.get(_s)or[]]
		if M not in N:N.append(M)
		H[_s]=N;H[_j]=M;save_cfg(B);P=I if I.isdigit()else'';V=str(K.get(_F)or'');return jsonify({_E:_A,'existing':_A,_B:M,_D:K.get(_D)or E,_k:bool(K.get(_k)),'defaultPort':V,'portMatched':not P or P==V,'givenPort':P,_s:N,_A3:all_proxies(B),'message':'「'+(K.get(_D)or E)+'」已经在清单里了'}),200
	if not I.isdigit()or not 0<int(I)<65536:return jsonify({_E:_C,_Y:'端口需为 1-65535 的数字'}),200
	if J not in(_K,_R,_U,_f):J=_K
	W=_R,_U,_f;X=A.get(_O);D=[]
	if isinstance(X,list):
		for c in X:
			Q=str(c).strip().lower()
			if Q in W and Q not in D:D.append(Q)
	if not D:D=[_R]if J.startswith(_R)else[J]
	D=[A for A in W if A in D];R=(A.get(_M)or'').strip();S=(A.get(_N)or'').strip()
	for(d,Y)in(('官网',R),('GitHub',S)):
		if Y and not re.match('^https?://',Y,re.I):return jsonify({_E:_C,_Y:d+'地址需以 http:// 或 https:// 开头'}),200
	O=A.get(_P)
	if isinstance(O,str):F=[A.strip()for A in O.replace('\r\n','\n').split('\n')if A.strip()]
	elif isinstance(O,list):F=[str(A).strip()for A in O if str(A).strip()]
	else:F=[]
	F=[A[:400]for A in F[:20]];C='c_'+re.sub('[^0-9a-zA-Z\\u4e00-\\u9fa5]','',E).lower()or'c_1';G=next((A for A in L if A.get(_B)==C),_b)
	if G:
		G[_F]=I;G[_G]=J;G[_O]=D;G[_M]=R;G[_N]=S
		if F:G[_P]=F
	else:L.append({_B:C,_D:E,_F:I,_G:J,_O:D,_M:R,_N:S,_P:F,_Q:make_brand(E)})
	H[_k]=L;save_cfg(B);Z='';a=A.get('logo')or''
	if a:
		e,Z=save_logo(C,a,A.get('logoExt')or'')
		if not e:return jsonify({_E:_A,_B:C,'logoError':Z,_A3:all_proxies(B)}),200
	return jsonify({_E:_A,_B:C,_A3:all_proxies(B)})
@app.route('/api/proxy/logo',methods=[_i])
def api_proxy_logo():
	'给任意软件（含预设）单独上传 logo。\n\n    {"id":"hiddify","logo":"data:image/png;base64,..."}\n    ';B=request.get_json(force=_A,silent=_A)or{};A=(B.get(_B)or'').strip()
	if not A or not re.match('^[0-9a-zA-Z_\\u4e00-\\u9fa5\\-]+$',A):return jsonify({_E:_C,_Y:'id 不合法'}),200
	C=B.get('logo')or''
	if not C:return jsonify({_E:_C,_Y:'没有收到图片'}),200
	D,E=save_logo(A,C,B.get('logoExt')or'')
	if not D:return jsonify({_E:_C,_Y:E}),200
	return jsonify({_E:_A,_B:A,_A3:all_proxies(load_cfg())})
@app.route('/api/proxy/discover',methods=[_i])
def api_proxy_discover():
	'从 NAS 侧反向探测「你电脑上现在有哪些代理软件在跑」。\n\n    页面跑在 NAS 上，浏览器拿不到你电脑的已装软件清单（网页没有读注册表/目录的权限，\n    也不该有）。能做且不越界的是：NAS 和你电脑同处一个局域网，NAS 逐个试\n    清单里各软件的**默认代理端口**，通的就是正在运行、且已监听局域网的。\n\n    严格限定范围（避免变成端口扫描器）：\n      - 只试 PROXY_PRESETS 里写好的一两个默认端口，不扫端口段、不做全端口扫描\n      - 不读取、不上传你电脑上的任何文件 / 安装路径 / 进程列表\n      - host 必须由用户/页面给出（默认取发起请求的那台机器的 IP）\n\n    返回 {"ok":True, "host":..., "found":[{id,name,port,scheme,evidence}], "tried":N}\n    ';import socket as D;J=request.get_json(force=_A,silent=_A)or{};B=(J.get(_d)or'').strip()
	if not B:G=request.remote_addr or'';B=''if G in(_A8,'::1','')else G
	if not B:B=(request.host or'').split(_h)[0]
	if not B:return jsonify({_E:_C,_Y:'拿不到你的电脑地址，请手动填写'}),200
	def K(port,timeout=.8):
		A=D.socket(D.AF_INET,D.SOCK_STREAM);A.settimeout(timeout)
		try:A.connect((B,int(port)));return _A
		except Exception:return _C
		finally:
			try:A.close()
			except Exception:0
	H=[];I=0;L=load_cfg()
	for A in all_proxies(L):
		if A.get(_B)==_r:continue
		if A.get(_S)is _C:continue
		C=[]
		if str(A.get(_F)or'').isdigit():C.append(str(A.get(_F)))
		for E in A.get(_V)or[]:
			if str(E).isdigit()and str(E)not in C:C.append(str(E))
		for F in C[:2]:
			I+=1
			if K(F):H.append({_B:A.get(_B),_D:A.get(_D),_F:F,_G:A.get(_G)or'',_o:bool(A.get(_o)),_k:bool(A.get(_k)),'evidence':'默认端口 '+F+' 能从 NAS 连上（说明正在运行且已允许局域网连接）'});break
	return jsonify({_E:_A,_d:B,'found':H,'tried':I,_L:'只探测了清单里各软件的默认端口，未做端口扫描，也未读取你电脑任何文件'})
@app.route('/api/proxy/testall',methods=[_i])
def api_proxy_testall():
	'一次把「你已勾选的几个软件」全测一遍，给出哪个能用、哪个不通。\n\n    body: {"host":"代理软件所在机器IP", "ids":["hiddify","karing",...],\n           "overrides":{"karing":"3066"}, "user":"hiddify","password":"..."}\n\n    和 /api/proxy/probe 的区别：probe 只测一个软件的端口；\n    这个会按每个软件**各自的**端口与认证分别真发一次代理请求，\n    这样「A 不通就换 B」时能一眼看出 B 到底通不通，而不是靠猜。\n    ';S='good';import socket as G;H=request.get_json(force=_A,silent=_A)or{};B=(H.get(_d)or'').strip()
	if not B:L=request.remote_addr or'';B=''if L in(_A8,'::1','')else L
	if not B:B=(request.host or'').split(_h)[0]
	I=H.get('ids')
	if not isinstance(I,list)or not I:return jsonify({_E:_C,_Y:'缺少 ids（要测哪几个软件）'}),200
	J=H.get('overrides')or{}
	if not isinstance(J,dict):J={}
	M=load_cfg();T=M.get(_Z)or{};U={A[_B]:A for A in all_proxies(M)if A.get(_B)!=_r};V=[_Au,_Av]
	def W(p,timeout=1.5):
		A=G.socket(G.AF_INET,G.SOCK_STREAM);A.settimeout(timeout);C=time.time()
		try:A.connect((B,int(p)));return _A,int((time.time()-C)*1000)
		except Exception:return _C,_b
		finally:
			try:A.close()
			except Exception:0
	def X(port,scheme,user,pwd):
		C=port;C=int(C);F=user+(_h+pwd if pwd else'')+'@'if user else'';E=(scheme or'').startswith(_AY);G=_Aw if E else'--proxy';H=_Ax%(_K if E else _U,F,B,C);A=''
		for I in V:
			J=time.time()
			try:
				K=subprocess.run(['curl','-s','-o',_Ay,'-m','10','-w',_Az,G,H,I],capture_output=_A,timeout=18);D=K.stdout.decode(_q,_A1).strip();L=int((time.time()-J)*1000)
				if D in('200','401','403','404'):return _A,D,L,''
				A='HTTP %s'%(D or'无响应')
			except subprocess.TimeoutExpired:A='超时'
			except Exception as M:A=str(M)[:40]
		return _C,'',_b,A
	F=[]
	for D in I[:12]:
		C=U.get(str(D))
		if not C:continue
		E=str(J.get(D)or C.get(_F)or'').strip()
		if not E.isdigit():F.append({_B:D,_D:C.get(_D),_F:E,_u:'noport',_E:_C,_A4:'没填端口'});continue
		Y=T.get(_o)or{};K=Y.get(D)or{};N=(K.get(_e)or'').strip();Z=K.get(_c)or K.get('pass')or'';O,a=W(E);A={_B:D,_D:C.get(_D),_F:E,_G:C.get(_G)or'',_AZ:O,'tcpMs':a,_E:_C,_A6:'','ms':_b,_A4:''}
		if not O:A[_u]='closed';A[_A4]='端口不通：软件没开「允许局域网连接」，或没在运行'
		else:
			P,Q,R,b=X(E,C.get(_G),N,Z);A[_E]=P
			if P:A[_u]=S;A[_A6]=Q;A['ms']=R;A[_A4]='可用（HTTP %s，%dms）'%(Q,R or 0)
			else:A[_u]='badproxy';A[_A4]='端口通但不能当代理：'+(b or'无响应')+('（可能需认证）'if not N else'')
		F.append(A)
	c=[A for A in F if A[_E]];return jsonify({_E:_A,_d:B,'results':F,S:[A[_B]for A in c],_L:'逐个软件真发一次代理请求（不是只看端口通不通）'})
@app.route('/api/proxy/probe',methods=[_i])
def api_proxy_probe():
	'从服务所在机器（NAS）侧验证【用户指定的少量端口】是否真的能当代理用。\n\n    只测用户点名的那一两个端口，不扫端口段、不读客户机器任何文件。\n\n    做三级判断，因为「TCP 通了」不代表「能当代理」：\n      1. reachable  —— TCP 能连上（说明端口绑了 0.0.0.0）\n      2. proxy_ok   —— 真发一次代理请求，能拿到目标站点响应\n      3. 失败原因   —— 需要认证 / 不是代理 / 只绑了 127.0.0.1\n    ';X='proxyMs';W='testUrl';V='ports';P='proxyOk';C=request.get_json(force=_A,silent=_A)or{};B=(C.get(_d)or'').strip()
	if not B:Q=request.remote_addr or'';B=''if Q in(_A8,'::1','')else Q
	if not B:B=(request.host or'').split(_h)[0]
	I=C.get(V)
	if isinstance(I,(str,int)):I=[I]
	G=[]
	for H in I or[]:
		J=str(H).strip()
		if J.isdigit()and 0<int(J)<65536:G.append(int(J))
	G=sorted(set(G))
	if not G:return jsonify({_E:_C,_Y:'请提供要验证的端口，例如 {"ports":[12338]}'}),200
	K=(C.get(_G)or _K).strip().lower();D=(C.get(_e)or'').strip();E=C.get(_c)or''
	if E in('','（密码见连接设置）'):E=''
	if not D:Y=load_cfg().get(_Z)or{};Z=Y.get(_o)or{};L=Z.get(C.get(_B)or'')or{};D=(L.get(_e)or'').strip();E=E or L.get(_c)or L.get('pass')or''
	a=[_Au,_Av]
	def b(p):
		A=socket.socket(socket.AF_INET,socket.SOCK_STREAM);A.settimeout(1.5);C=time.time()
		try:A.connect((B,p));return _A,int((time.time()-C)*1000)
		except Exception:return _C,_b
		finally:
			try:A.close()
			except Exception:0
	def c(p):
		'真发一次代理请求。返回 (ok, code, url, ms, err)';F=''
		if D:F=D+(_h+E if E else'')+'@'
		H=_Aw if K.startswith(_AY)else'--proxy';I=_Ax%(_K if K.startswith(_AY)else _U,F,B,p);A=''
		for G in a:
			J=time.time()
			try:
				L=subprocess.run(['curl','-s','-o',_Ay,'-m','12','-w',_Az,H,I,G],capture_output=_A,timeout=20);C=L.stdout.decode(_q,_A1).strip();M=int((time.time()-J)*1000)
				if C in('200','401','403','404'):return _A,C,G,M,''
				A='HTTP %s'%(C or'无响应')
			except subprocess.TimeoutExpired:A='超时'
			except Exception as N:A=str(N)[:50]
		return _C,'','',_b,A
	F=[]
	for H in G:
		R,d=b(H);A={_F:H,_AZ:R,'ms':d,P:_C,_A6:'',W:'','err':''}
		if R:
			S,M,e,f,T=c(H);A[P]=S;A[_A6]=M;A[W]=e;A[X]=f
			if not S:
				A['err']=T
				if'000'in str(T)or'407'in str(M)or not M:A[_A4]='需要认证'if not D else'认证信息可能不对，或该端口不是 SOCKS 代理'
		else:A[_A4]='端口不通：软件未开「允许局域网连接」，或只绑了 127.0.0.1'
		F.append(A)
	N=[A[_F]for A in F if A[P]];U=[A[_F]for A in F if A[_AZ]]
	if N:O='可以用：端口 %s 已确认能拉镜像（HTTP %s，%dms）'%(','.join(map(str,N)),F[0].get(_A6)or'200',F[0].get(X)or 0)
	elif U:O='端口通但不是可用代理（可能需要认证或协议不匹配）'
	else:O='端口不通：请在代理软件里打开「允许局域网连接」'
	return jsonify({_E:_A,_d:B,_G:K,'authenticated':bool(D),V:F,'open':U,'usable':N,_L:O})
def open_browser():time.sleep(1.2);A=os.environ.get('NDM_HOST',_A8);B=os.environ.get(_AO,'8760');webbrowser.open('http://%s:%s'%(_A8 if A=='0.0.0.0'else A,B))
if __name__=='__main__':
	HOST=os.environ.get('NDM_HOST',_A8);PORT=int(os.environ.get(_AO,'8760'));print('='*60);print('  DockerBuddy —— NAS Docker 管理助手');print('  本机访问： http://127.0.0.1:%d'%PORT)
	if HOST=='0.0.0.0':print('  局域网访问： http://<本机IP>:%d'%PORT)
	print('  按 Ctrl+C 停止');print('='*60)
	if os.environ.get('NDM_NO_BROWSER')!='1':threading.Thread(target=open_browser,daemon=_A).start()
	app.run(host=HOST,port=PORT,debug=_C,use_reloader=_C,threaded=_A)