# 부록 C. 오류 해결

오류 메시지는 **맨 아래 줄부터** 읽는다. 대부분 "무엇이 왜 안 됐는지" 가 영어로 짧게 적혀 있다. 모르는 메시지는 그대로 복사해서 검색하면 같은 문제를 겪은 사람의 글을 찾을 수 있다.

## C-1. WSL 설치와 실행

**`WslRegisterDistribution failed with error: 0x80370102` / "가상 머신 플랫폼을 사용하도록 설정하세요"**

PC 의 가상화 기능이 꺼져 있다.

1. 작업 관리자(`Ctrl+Shift+Esc`) → **성능** → **CPU** 오른쪽 아래 **가상화: 사용** 인지 본다.
2. "사용 안 함" 이면 PC 를 다시 시작하며 BIOS(보통 `F2` 또는 `Del`)에 들어가 **Intel VT-x** 또는 **AMD SVM** 을 Enabled 로 바꾼다.
3. 관리자 PowerShell 에서 `wsl --install` 을 다시 실행한다.

**WSL 이 너무 오래된 버전이라는 오류** - 관리자 PowerShell 에서 `wsl --update`.

**Ubuntu 비밀번호를 잊어버렸다** - PowerShell 에서 root 로 들어가 바꾼다.

**[PS]**

```powershell
wsl -u root                  # Ubuntu 에 root 로 들어간다 (비밀번호를 묻지 않는다)
```

```bash
passwd hong                  # hong 의 새 비밀번호 두 번 입력 (hong 자리에 내 사용자 이름)
exit
```

**`System has not been booted with systemd as init system`** - WSL 에서 systemd 가 꺼져 있다. 아래처럼 켜고 WSL 을 다시 시작한다.

```bash
sudo nano /etc/wsl.conf      # 아래 두 줄을 적고 저장 (Ctrl+O, Enter, Ctrl+X)
```

```text
[boot]
systemd=true
```

**[PS]**

```powershell
wsl --shutdown               # WSL 을 완전히 끈다. 다시 Ubuntu 를 열면 systemd 가 켜져 있다
```

## C-2. 명령과 파일

**`command not found`** - 1) 철자·대소문자 확인 2) 설치가 안 된 프로그램이면 우분투가 알려 주는 `sudo apt install ...` 을 따른다 3) 내가 만든 스크립트라면 `./이름` 처럼 위치를 붙이거나 PATH 에 넣는다(7-3).

**`No such file or directory`** - 그 경로에 파일이 없다. `pwd` 로 지금 위치를 확인하고, `ls` 로 이름을 확인한다. **Tab 자동 완성**을 쓰면 이 오류가 거의 사라진다.

**`Permission denied`** - 권한이 없다. `ls -l` 로 주인과 권한을 본다.
- 스크립트 실행이 거절되면 → `chmod +x 파일`
- 시스템 파일(`/etc` 등)을 고치려는 것이면 → `sudo`
- 내 홈 안의 파일인데 거절되면 → 전에 sudo 로 만들어서 주인이 root 일 수 있다. `sudo chown 나:나 파일`

**`/bin/bash^M: bad interpreter`** - Windows 에서 만든 파일이라 줄 끝에 `\r` (CRLF) 이 붙어 있다.

<!-- run: chA/crlf -->

```text
hong@mypc:~/linux-lab$ ./win.sh
-bash: ./win.sh: /bin/bash^M: bad interpreter: No such file or directory
hong@mypc:~/linux-lab$ file win.sh
win.sh: Bourne-Again shell script, ASCII text executable, with CRLF line terminators
hong@mypc:~/linux-lab$ sed -i 's/\r$//' win.sh
hong@mypc:~/linux-lab$ ./win.sh
hi
```

`sed -i 's/\r$//' 파일` 로 줄 끝의 `\r` 을 지우면 된다. VS Code 에서는 오른쪽 아래 `CRLF` 를 눌러 `LF` 로 바꾸고 저장한다. 처음부터 리눅스 쪽(`~` 아래)에서 nano 나 VS Code(WSL) 로 만들면 생기지 않는다.

**화면이 이상해졌다 (글자가 깨지고 줄이 엉망)** - 프로그램 파일을 `cat` 했을 때 생긴다. `reset` 을 치고 Enter (글자가 안 보여도 그대로 친다).

**명령이 끝나지 않는다** - `Ctrl+C`. `less`, `man`, `top` 이라면 `q`. vim 이라면 `Esc` 를 누르고 `:q!` Enter.

## C-3. apt

**`Could not get lock /var/lib/dpkg/lock-frontend`** - 다른 apt 가 실행 중이다 (서버를 막 켰을 때 자동 업데이트가 돌기도 한다). 1~2분 기다렸다 다시 한다. 다른 터미널에서 apt 를 실행 중이면 그것이 끝나기를 기다린다.

**`Unable to locate package 이름`** - 목록이 오래됐거나 이름이 틀렸다. `sudo apt update` 를 먼저 하고, `apt search 낱말` 로 정확한 이름을 찾는다.

**`404 Not Found` (설치 중)** - 목록이 오래됐다. `sudo apt update` 후 다시 설치.

## C-4. ssh 와 네트워크

| 오류 | 원인과 해결 |
|---|---|
| `Connection refused` | 서버에 ssh 서버가 안 돌고 있거나 포트가 다르다. 서버에서 `systemctl status ssh` |
| `Connection timed out` | 길이 막혔다. IP 주소가 맞는지, EC2 라면 **보안 그룹**에 22번 포트가 열렸는지, 서버가 켜져 있는지 |
| `Permission denied (publickey)` | 키가 맞지 않는다. `-i` 로 준 키 파일이 맞는지, 사용자 이름(EC2 우분투는 `ubuntu`)이 맞는지 |
| `WARNING: UNPROTECTED PRIVATE KEY FILE!` | 개인 키 권한이 너무 열려 있다. `chmod 400 키파일` (또는 600) |
| `REMOTE HOST IDENTIFICATION HAS CHANGED!` | 같은 주소의 서버가 바뀌었다 (EC2 를 새로 만들면 흔하다). `ssh-keygen -R 서버주소` 로 옛 기록을 지우고 다시 접속 |
| `Could not resolve hostname` | 서버 이름(도메인) 철자 확인, `ping 8.8.8.8` 로 인터넷 연결 확인 |

> Windows 에서 `.pem` 키를 쓸 때는 WSL 안으로 복사해서 쓰자. `/mnt/c/...` 에 있는 파일은 `chmod` 가 듣지 않아 `UNPROTECTED PRIVATE KEY FILE` 오류가 계속 난다.

```bash
mkdir -p ~/.ssh
cp /mnt/c/Users/내사용자/Downloads/mykey.pem ~/.ssh/     # Windows 다운로드 폴더의 키를 리눅스 쪽으로
chmod 400 ~/.ssh/mykey.pem
ssh -i ~/.ssh/mykey.pem ubuntu@서버IP
```

**`curl: (7) Failed to connect to localhost port 80`** - 그 포트에서 기다리는 프로그램이 없다. `systemctl status nginx`, `sudo ss -tlnp` 로 확인 (8-2).

## C-5. 디스크

**`No space left on device`** - 디스크가 꽉 찼다. `df -h` 로 확인하고, `du -sh /var/log/* | sort -h` 처럼 큰 디렉터리를 찾는다. 오래된 로그, 쓰지 않는 Docker 이미지(`docker system prune`)가 흔한 범인이다.
