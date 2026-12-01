# 부록 E. 확인 문제와 실습 풀이

## 1장

1. 사용자 `kim`, 컴퓨터 `web01`, 지금 디렉터리 `/var/log`.
2. `ls -lah` (순서는 상관없다. `ls -hal` 도 같다)
3. 리눅스는 대소문자를 가린다. 명령 이름은 소문자 `ls` 다.
4. `q`
5. `Ctrl+C` 로 멈춘다. (`less`·`man` 같은 화면이면 `q`)

## 2장

1. `/home/hong/linux-lab/docs` (한 단계 위 `linux-lab` 의 `docs`)
2. 디렉터리를 복사하는 `-r` 옵션. `cp -r docs backup`
3. `mv a.txt b.txt`
4. `-p` 를 붙인다. `mkdir -p a/b/c`
5. `ls *.log` 또는 `echo *.log` 로 같은 와일드카드를 먼저 본다.

**2-12 실습 풀이**

```bash
cd ~/linux-lab
mkdir -p project/src project/backup      # 1. 한 번에 (mkdir 뒤에 여러 개를 줄 수 있다)
cp memo.txt project/src/                 # 2.
mv project/src/memo.txt project/src/todo.txt   # 3.
cp -r docs project/backup/               # 4.
ls -R project                            # 5.
rm -r project                            # 6.
```

## 3장

1. `tail -n 20 파일`
2. `>` 로 두 번이면 **1줄** (두 번째가 덮어쓴다). `>>` 로 두 번이면 **2줄**.
3. `Ctrl+O` → Enter → `Ctrl+X`
4. `Esc` → `:q!` → Enter
5. `tail -f /var/log/app.log` (멈출 때 `Ctrl+C`)

## 4장

1. `grep -c WARN logs/app.log` 또는 `grep WARN logs/app.log | wc -l`
2. `find ~ -name "*.md"`
3. `uniq` 는 **바로 붙어 있는** 같은 줄만 합친다. 정렬하지 않으면 떨어져 있는 apple 들이 따로따로 세어져 `1 apple` 이 여러 번 나온다.
4. `cut -d, -f3 students.csv | sort -rn`
5. `2> /dev/null`

**4-7 실습 풀이**

```bash
wc -l logs/access.log                                     # 1. 전체 줄 수
grep -c " 404 " logs/access.log                           # 2. 404 개수
cut -d" " -f7 logs/access.log | sort | uniq -c | sort -rn # 3. 주소별 요청 수, 많은 순
grep POST logs/access.log > post.txt                      # 4. POST 만 저장
```

<!-- run: ch04/mission -->

```text
hong@mypc:~/linux-lab$ wc -l logs/access.log
40 logs/access.log
hong@mypc:~/linux-lab$ grep -c " 404 " logs/access.log
7
hong@mypc:~/linux-lab$ cut -d" " -f7 logs/access.log | sort | uniq -c | sort -rn
     11 /board
      7 /favicon.ico
      6 /login
      4 /board/3
      4 /api/posts
      4 /
      2 /index.html
      2 /admin
hong@mypc:~/linux-lab$ grep POST logs/access.log > post.txt
hong@mypc:~/linux-lab$ cat post.txt
192.168.0.12 - - [01/Dec/2026:09:13:36 +0900] "POST /login HTTP/1.1" 500 4742
10.0.0.7 - - [01/Dec/2026:09:13:02 +0900] "POST /login HTTP/1.1" 500 2318
192.168.0.11 - - [01/Dec/2026:09:15:46 +0900] "POST /login HTTP/1.1" 200 4690
10.0.0.7 - - [01/Dec/2026:09:16:12 +0900] "POST /login HTTP/1.1" 200 2611
203.0.113.50 - - [01/Dec/2026:09:16:38 +0900] "POST /api/posts HTTP/1.1" 201 120
10.0.0.7 - - [01/Dec/2026:09:18:09 +0900] "POST /login HTTP/1.1" 200 3569
192.168.0.11 - - [01/Dec/2026:09:19:14 +0900] "POST /login HTTP/1.1" 500 4904
```

## 5장

1. `ls -l` 로 그 파일(과 디렉터리)의 **주인과 권한**을 보고, 내가 해도 되는 일인지 생각한다. 내 홈 안의 일이라면 sudo 가 아니라 권한(`chmod`)이나 주인(`chown`) 문제일 가능성이 크다.
2. 그룹(`r-x`)은 읽기와 실행을 할 수 있다. 고칠 수는 없다.
3. `-rw-r-----` (6=rw-, 4=r--, 0=---)
4. `chmod +x deploy.sh`
5. 들어갈 수 없다. 디렉터리에 들어가려면 `x` 권한이 필요한데 주인 권한이 `rw-` 라서 `x` 가 없다.

**5-7 실습 풀이**

```bash
cd ~/linux-lab
mkdir private && chmod 700 private       # 1.
echo "echo 실행 성공" > run.sh            # 2.
chmod +x run.sh
./run.sh
# 3. rw- r-- --- = 6 4 0 → 640
chmod 600 secret.env                     # 4.
```

## 6장

1. `sudo apt update` (목록을 새로 받은 뒤 다시 설치)
2. `top` (또는 `htop`)
3. `kill 4321`. 그래도 안 끝나면 `kill -9 4321`.
4. `Ctrl+Z` 로 멈춘 뒤 `bg`.
5. `sudo systemctl restart nginx`

**6-6 실습 풀이**

```bash
sudo apt install -y htop && htop          # 1. q 로 나온다
sleep 300 & sleep 300 &                   # 2.
jobs
pkill sleep
sudo systemctl stop nginx                 # 3.
sudo systemctl disable nginx
systemctl status nginx                    # Active: inactive (dead), disabled
sudo systemctl enable --now nginx         # --now: enable 하면서 바로 start 까지
```

## 7장

1. `=` 양쪽에 빈칸이 있다. `count=3` 으로 붙여 쓴다.
2. `$HOME` (글자 그대로) / `/home/hong` (값으로 바뀐다)
3. 그 명령의 프로그램 파일이 실제로 있는 위치 (PATH 에서 찾은 곳)
4. ① `chmod +x ~/bin/deploy` 로 실행 권한 ② `~/.bashrc` 에 `export PATH="$PATH:$HOME/bin"` 을 적고 `source ~/.bashrc`
5. alias 는 그 터미널에서만 살아 있다. `~/.bashrc` 끝에 적어 두면 터미널을 열 때마다 만들어진다.

**7-6 실습 풀이**

```bash
course=linux                                              # 1.
echo "이 과정은 $course 입니다"
echo "alias logs='cd ~/linux-lab/logs && ls -l'" >> ~/.bashrc   # 2.
source ~/.bashrc
logs
export APP_ENV=dev                                        # 3.
bash -c 'echo $APP_ENV'
```

## 8장

1. `systemctl status 서비스` (돌고 있나), `sudo ss -tlnp` (그 포트에서 기다리나). 그리고 `curl http://localhost` 로 서버 안에서는 응답하는지 본다.
2. 서버는 응답했지만 그 주소의 페이지가 **없다**는 뜻이다.
3. `ssh ubuntu@10.0.0.5`
4. `scp app.jar ubuntu@10.0.0.5:/home/ubuntu/` (`~/` 로 써도 된다)
5. `chmod 400 mykey.pem` (또는 600). WSL 이라면 키를 `/mnt/c` 가 아닌 `~/.ssh` 로 옮긴 뒤 바꾼다.

**8-8 실습 풀이**

```bash
curl -s -o ubuntu.html https://ubuntu.com             # 1.
ls -lh ubuntu.html
ssh kim@localhost                                     # 2. kim 으로 접속
echo "kim 이 만든 파일" > ~/hello_from_kim.txt          #    (kim 쪽에서 실행)
exit
scp kim@localhost:~/hello_from_kim.txt ~/linux-lab/   #    내 쪽으로 가져오기
sudo pkill -u kim                                     # 3. kim 으로 남은 프로세스 끝내기
sudo userdel -r kim
sudo systemctl disable --now ssh.socket ssh
```

## 9장

1. 이 파일을 `/bin/bash` 프로그램으로 실행하라는 표시 (셔뱅).
2. `$2` 는 `b`, `$#` 는 `3`.
3. `[` 뒤와 `]` 앞에 빈칸이 없다. `if [ $n -gt 10 ]; then`
4. `tar -czf logs_backup.tar.gz logs` / `tar -xzf logs_backup.tar.gz -C /tmp`
5. `30 0 * * 0 /home/hong/clean.sh` (요일 0 = 일요일, 7 도 일요일)
