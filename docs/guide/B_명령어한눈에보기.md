# 부록 B. 명령어 한눈에 보기

## 둘러보기와 파일 (1~3장)

| 명령 | 뜻 | 예 |
|---|---|---|
| `pwd` | 지금 위치 | `pwd` |
| `ls` | 목록 (`-l` 자세히, `-a` 숨김, `-h` 크기) | `ls -lah` |
| `cd` | 이동 (`..` 위, `~` 홈, `-` 전 위치) | `cd ~/linux-lab` |
| `mkdir` | 디렉터리 만들기 (`-p` 중간까지) | `mkdir -p a/b/c` |
| `touch` | 빈 파일 | `touch a.txt` |
| `cp` | 복사 (`-r` 디렉터리) | `cp -r docs backup` |
| `mv` | 옮기기, 이름 바꾸기 | `mv a.txt b.txt` |
| `rm` | 지우기 (`-r` 디렉터리, `-i` 묻기). 되살릴 수 없음 | `rm -r old` |
| `cat` / `less` | 전체 보기 / 쪽씩 보기 (q 나가기) | `less big.log` |
| `head` / `tail` | 앞 / 뒤 n줄 (`-n 20`), `tail -f` 지켜보기 | `tail -f app.log` |
| `nano` | 편집 (Ctrl+O 저장, Ctrl+X 나가기) | `nano .bashrc` |
| `vim` | 편집 (i 입력, Esc, `:wq` 저장 후 나가기, `:q!` 버리기) | `vim a.txt` |
| `man` / `--help` | 설명서 / 짧은 사용법 | `man ls` |

## 찾기와 처리 (4장)

| 명령 | 뜻 | 예 |
|---|---|---|
| `grep` | 줄 찾기 (`-n` `-c` `-i` `-v` `-r`) | `grep -n ERROR app.log` |
| `find` | 파일 찾기 | `find . -name "*.log" -type f` |
| `\|` | 앞 출력 → 뒤 입력 | `ps aux \| grep nginx` |
| `wc -l` | 줄 수 | `grep ERROR a.log \| wc -l` |
| `sort` / `uniq -c` | 정렬 / 중복 세기 | `sort a \| uniq -c \| sort -rn` |
| `cut` | 열 뽑기 (`-d` 구분, `-f` 번호) | `cut -d, -f1 a.csv` |
| `>` `>>` | 출력을 파일로 (덮어쓰기 / 덧붙이기) | `ls > list.txt` |
| `2>` `2>&1` | 오류를 파일로 / 오류도 출력과 함께 | `cmd > log 2>&1` |
| `/dev/null` | 버리는 곳 | `find / -name x 2>/dev/null` |

## 권한과 관리 (5~6장)

| 명령 | 뜻 | 예 |
|---|---|---|
| `sudo` | 관리자 권한으로 한 번 | `sudo apt update` |
| `chmod` | 권한 바꾸기 | `chmod +x run.sh`, `chmod 600 key` |
| `chown` | 주인 바꾸기 | `sudo chown hong:hong a.txt` |
| `id` / `whoami` | 내 사용자·그룹 | `id` |
| `apt` | 패키지 (`update`, `install -y`, `remove`, `search`, `show`) | `sudo apt install -y tree` |
| `ps aux` / `top` | 프로세스 목록 / 실시간 | `ps aux \| grep java` |
| `kill` / `pkill` | 프로세스 끝내기 (`-9` 강제) | `kill 1234` |
| `&` `jobs` `fg` `bg` `Ctrl+Z` | 작업 관리 | `sleep 100 &` |
| `systemctl` | 서비스 (`status` `start` `stop` `restart` `enable`) | `sudo systemctl restart nginx` |
| `journalctl -u` | 서비스 로그 | `journalctl -u nginx -f` |

## 환경과 네트워크 (7~8장)

| 명령 | 뜻 | 예 |
|---|---|---|
| `변수=값`, `$변수` | 셸 변수 (= 양쪽 빈칸 없음) | `name=hong; echo $name` |
| `export` | 환경 변수로 | `export APP_ENV=prod` |
| `which` / `type` | 명령의 위치 / 종류 | `which python3` |
| `source` | 설정 파일 다시 읽기 | `source ~/.bashrc` |
| `alias` | 줄임 명령 | `alias ll='ls -alF'` |
| `ip -br addr` / `hostname -I` | 내 IP | |
| `ping -c 3` | 연결 확인 | `ping -c 3 8.8.8.8` |
| `curl` | 웹 요청 (`-I` 헤더, `-o` 저장, `-s` 조용히) | `curl -I http://localhost` |
| `ss -tlnp` | 기다리는 포트 (sudo 로 프로그램 이름까지) | `sudo ss -tlnp` |
| `ssh` | 원격 접속 (`-i` 키 파일) | `ssh -i key.pem ubuntu@IP` |
| `scp` | 원격 복사 (`-r` 디렉터리) | `scp app.jar ubuntu@IP:~/` |
| `ssh-keygen` / `ssh-copy-id` | 키 만들기 / 서버에 등록 | `ssh-keygen -t ed25519` |

## 스크립트 (9장)

| 쓰는 법 | 뜻 |
|---|---|
| `#!/bin/bash` | 첫 줄 (bash 로 실행) |
| `$1` `$#` `$0` `$?` | 인자, 인자 개수, 스크립트 이름, 앞 명령의 종료 코드 |
| `$(명령)` | 명령의 결과 |
| `read -p "안내" 변수` | 입력받기 |
| `if [ 조건 ]; then ... fi` | 조건 (`-f` `-d` `-eq` `-gt` `=` `!`) |
| `for x in 목록; do ... done` | 반복 |
| `&&` / `\|\|` | 성공하면 / 실패하면 다음 명령 |
| `tar -czf` / `-tzf` / `-xzf` | 묶고 압축 / 목록 / 풀기 |
| `crontab -e` | 정해진 시각에 실행 (`분 시 일 월 요일 명령`) |

## 단축키

| 키 | 뜻 |
|---|---|
| `Tab` (두 번) | 자동 완성 (후보 목록) |
| `↑` `↓`, `Ctrl+R` | 지난 명령, 지난 명령 찾기 |
| `Ctrl+C` | 실행 중인 명령 끝내기 |
| `Ctrl+Z` | 멈춰 두기 (`fg` 로 다시) |
| `Ctrl+L` | 화면 지우기 |
| `Ctrl+A` / `Ctrl+E` / `Ctrl+U` | 줄 처음 / 끝 / 커서 앞 지우기 |
| `Ctrl+D` | 입력 끝, 터미널 닫기 |
| `q` | `less`, `man`, `top` 에서 나가기 |
