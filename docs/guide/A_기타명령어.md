# 부록 A. 기타 명령어

본문에서 다루지 않았지만 알아 두면 쓸모 있는 명령이다. 필요할 때 찾아 쓰자.

## A-1. 디스크와 메모리, 시스템 정보

```bash
df -h /                      # / 가 들어 있는 디스크의 전체 / 사용 / 남은 크기 (-h 읽기 쉽게, 경로를 빼면 모든 디스크)
du -sh ~/linux-lab           # 디렉터리가 차지하는 크기 (-s 합계만)
free -h                      # 메모리 사용량
uname -r                     # 리눅스 커널 버전 (-a 는 모두)
uptime                       # 켜진 지 얼마나 됐나, 부하 평균
```

<!-- run: chA/sysinfo -->

```text
hong@mypc:~$ df -h /
Filesystem      Size  Used Avail Use% Mounted on
overlay        1007G   14G  942G   2% /
hong@mypc:~$ du -sh ~/linux-lab
52K	/home/hong/linux-lab
hong@mypc:~$ free -h
               total        used        free      shared  buff/cache   available
Mem:            15Gi       1.1Gi        12Gi        47Mi       2.5Gi        14Gi
Swap:          4.0Gi          0B       4.0Gi
hong@mypc:~$ uname -r
6.18.58.1-microsoft-standard-WSL2
hong@mypc:~$ uptime
 10:26:36 up  1:06,  0 users,  load average: 0.39, 0.83, 0.84
```

> 서버에서 `No space left on device` 오류가 나면 `df -h` 로 꽉 찬 곳을 찾고, `du -sh /var/log/*` 처럼 어느 디렉터리가 큰지 좁혀 간다.

## A-2. 파일 비교와 바로가기

```bash
cd ~/linux-lab
cp memo.txt memo2.txt
echo "6. 복습하기" >> memo2.txt
diff memo.txt memo2.txt      # 두 파일의 다른 줄 ( > 는 오른쪽 파일에만 있는 줄)
ln -s logs/app.log app       # 심볼릭 링크(바로가기) 만들기: app → logs/app.log
ls -l app
head -n 2 app                # 바로가기로 원래 파일을 읽는다
```

<!-- run: chA/diff-ln -->

```text
hong@mypc:~$ cd ~/linux-lab
hong@mypc:~/linux-lab$ cp memo.txt memo2.txt
hong@mypc:~/linux-lab$ echo "6. 복습하기" >> memo2.txt
hong@mypc:~/linux-lab$ diff memo.txt memo2.txt
6a7
> 6. 복습하기
hong@mypc:~/linux-lab$ ln -s logs/app.log app
hong@mypc:~/linux-lab$ ls -l app
lrwxrwxrwx 1 hong hong 12 Dec  1 10:26 app -> logs/app.log
hong@mypc:~/linux-lab$ head -n 2 app
2026-12-01 10:00:34 [INFO ] 사용자 로그인 성공
2026-12-01 10:01:37 [WARN ] 응답이 느림 (1200ms)
```

3-8 에서 `file /usr/bin/ls` 가 `symbolic link` 라고 나온 것도 이 바로가기다.

## A-3. 글자 바꾸기와 열 뽑기 - sed, awk

```bash
sed 's/apple/사과/' fruits.txt | head -n 3        # s/찾을것/바꿀것/ : 줄마다 처음 하나를 바꿔서 보여 준다 (파일은 그대로)
sed -i 's/kiwi/키위/g' fruits.txt                  # -i: 파일을 직접 고친다, g: 줄 안의 모두
grep 키위 fruits.txt
awk '{print $1, $9}' logs/access.log | head -n 3  # 빈칸으로 나눈 1번째, 9번째 칸 (cut 보다 빈칸 여러 개에 강하다)
awk -F, 'NR > 1 && $3 >= 90 {print $1, $3}' students.csv   # -F, 쉼표로 나누고, 머리 줄(NR 1번째 줄)을 빼고 3번째 칸이 90 이상인 줄만
```

<!-- run: chA/sed-awk -->

```text
hong@mypc:~/linux-lab$ sed 's/apple/사과/' fruits.txt | head -n 3
사과
banana
cherry
hong@mypc:~/linux-lab$ sed -i 's/kiwi/키위/g' fruits.txt
hong@mypc:~/linux-lab$ grep 키위 fruits.txt
키위
hong@mypc:~/linux-lab$ awk '{print $1, $9}' logs/access.log | head -n 3
192.168.0.11 500
10.0.0.7 404
192.168.0.12 304
hong@mypc:~/linux-lab$ awk -F, 'NR > 1 && $3 >= 90 {print $1, $3}' students.csv
이서연 95
최지우 91
조은우 97
```

## A-4. 명령 기록 다시 쓰기

| 쓰는 법 | 뜻 |
|---|---|
| `!!` | 바로 앞 명령 전체. 예) `sudo !!` = 방금 명령을 sudo 로 다시 |
| `!$` | 바로 앞 명령의 마지막 인자. 예) `mkdir abc` 다음 `cd !$` |
| `!번호` | `history` 의 그 번호 명령 다시 실행 |

## A-5. 그 밖에

| 명령 | 하는 일 |
|---|---|
| `watch -n 2 명령` | 2초마다 명령을 다시 실행해 화면을 새로 그린다 (Ctrl+C 로 끝) |
| `nohup 명령 &` | 터미널을 닫아도 명령이 계속 돌게 한다 (출력은 `nohup.out`) |
| `xargs` | 앞 명령의 출력을 뒤 명령의 **인자**로. 예) `find . -name "*.tmp" \| xargs rm` |
| `tee 파일` | 받은 것을 화면과 파일에 함께 (9-7) |
| `zip -r a.zip 폴더` / `unzip a.zip` | zip 압축 / 풀기 |
| `wget 주소` | 파일 내려받기 |
| `last`, `who` | 로그인 기록, 지금 로그인한 사람 |
| `journalctl -f` | 시스템 로그를 실시간으로 |
| `sudo -i` | root 셸로 들어가기 (프롬프트가 `#`). 꼭 필요할 때만, 끝나면 `exit` |
| `passwd` | 내 비밀번호 바꾸기 |
| `tmux` | 터미널 하나를 여러 칸으로 나누고, ssh 가 끊겨도 작업을 살려 둔다 |
