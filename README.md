# 리눅스 터미널 기초 학습 교안

리눅스를 **처음 쓰는 학생**이 터미널에서 혼자 일할 수 있게 되는 **입문 과정(32시간, 4일)** 교안과 실습 파일입니다.
Windows 의 **WSL(Ubuntu)** 에서 실습하고, 같은 명령으로 클라우드 서버(EC2)·Docker 컨테이너를 다룰 수 있게 됩니다.
Docker, 배포(EC2·GitHub Actions) 교안을 듣기 전에 먼저 들으면 좋습니다.

**웹 교안: https://sinaboro.github.io/linux-terminal-basics/** (PC·휴대폰에서 장별로 읽기, 코드 복사 단추)

**교안 PDF: [docs/리눅스_터미널_기초_학습교안.pdf](docs/리눅스_터미널_기초_학습교안.pdf)**

| 장 | 내용 | 시간 |
|---|---|---|
| 0 | 과정 안내, WSL(Ubuntu) 설치, 실습 폴더 준비 | 2 |
| 1 | 터미널과 명령의 모양 - 프롬프트, 옵션, `--help`, `man`, Tab, 단축키 | 2 |
| 2 | 파일과 디렉터리 - 경로, `ls` `cd` `mkdir` `cp` `mv` `rm`, 와일드카드 | 4 |
| 3 | 파일 내용 보기와 편집 - `cat` `less` `head` `tail -f`, `>` `>>`, nano, vim | 3 |
| 4 | 찾기와 텍스트 처리 - `grep` `find`, 파이프, `sort` `uniq` `cut`, 리디렉션 | 5 |
| 5 | 사용자와 권한 - `sudo`, rwx, `chmod`(글자·숫자), `chown` | 3 |
| 6 | 패키지와 프로세스 - `apt`, `ps` `top` `kill`, 작업 관리, `systemctl` | 3 |
| 7 | 환경 변수와 셸 설정 - 변수, `export`, `PATH`, `.bashrc`, `alias` | 2 |
| 8 | 네트워크와 원격 접속 - `ip` `ping` `curl`, 포트, `ssh` `scp`, SSH 키, EC2 접속 | 3 |
| 9 | 셸 스크립트와 종합 실습 - 인자, `if`, `for`, `tar`, 백업·로그 보고서 스크립트, cron | 4 |
| 부록 | A 기타 명령어 · B 명령어 한눈에 보기 · C 오류 해결 · D 용어 풀이 · E 확인 문제 풀이 | 1 |

교안의 모든 실행 결과는 **Ubuntu 26.04 LTS 에서 실제로 실행해 얻은 것**입니다 (`tools/run_sessions.py`).

## 폴더 구성

```text
practice/                  실습 파일 (0장에서 ~/linux-lab 으로 복사해서 쓴다)
  memo.txt fruits.txt students.csv
  logs/access.log app.log  4장·9장 로그 분석용
  docs/                    2장 복사·이동, 4장 find 연습용
examples/                  9장 셸 스크립트 완성본 (greet, check_file, count_files, backup, log_report)
lab/Dockerfile             WSL 을 쓸 수 없을 때의 실습 컨테이너 (Ubuntu 26.04, 사용자 hong / 1234)
docs/
  guide/                   교안 원고 (Markdown)
  images/                  개념 그림, 터미널 화면
  리눅스_터미널_기초_학습교안.pdf
tools/
  run_sessions.py          sessions/*.txt 의 명령을 컨테이너의 진짜 터미널(tmux)에서 실행해 결과 상자를 채운다
  make_figures.py          개념 그림 + 터미널 화면 그림
  build_guide.py           원고 → PDF
  make_practice.py         practice/ 실습 파일 만들기 (난수 고정)
```

## 학생: 실습 준비 (WSL Ubuntu 터미널에서)

```bash
cd ~
git clone https://github.com/sinaboro/linux-terminal-basics.git
cp -r linux-terminal-basics/practice linux-lab
ls linux-lab
```

WSL 을 설치할 수 없는 PC 라면 Docker Desktop 으로 (PowerShell, 저장소 폴더에서):

```powershell
docker build -t linux-lab lab
docker run -it --name linux-lab -h mypc linux-lab     # 다음부터는 docker start -ai linux-lab
```

## 교안 다시 만들기 (강사용)

```powershell
pip install reportlab matplotlib pillow
docker build -t linux-lab lab; docker build -t linux-lab-rec tools/rec; docker build -t linux-lab-sysd tools/rec-systemd
python tools\run_sessions.py          # 결과 상자 다시 채우기 (몇 분 걸림, 인터넷 필요)
$env:D2CODING_DIR = "D2Coding 글꼴 폴더"  # 터미널 그림의 한글 글꼴 (없으면 Consolas)
python tools\make_figures.py
python tools\build_guide.py
```

강사 김대철
