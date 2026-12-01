"""실습 폴더(practice/) 의 연습 파일을 만든다.

    python tools/make_practice.py

난수 씨앗을 고정해서 몇 번을 돌려도 같은 파일이 나온다 (교안의 실행 결과와 늘 같게).
학생은 이 스크립트를 쓰지 않는다. 저장소의 practice/ 폴더를 복사해서 쓴다 (교안 0장).
"""

import random
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
P = ROOT / "practice"
random.seed(2026)


def write(rel, text):
    path = P / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    # 리눅스 파일이므로 줄 끝은 LF 로 저장한다 (Windows 의 CRLF 가 섞이면 스크립트가 깨진다)
    path.write_bytes(text.encode("utf-8"))
    print("만듦:", path.relative_to(ROOT))


write("README.txt", """리눅스 터미널 기초 실습 폴더입니다.
교안 0장의 안내대로 홈 폴더에 linux-lab 이라는 이름으로 복사해서 씁니다.

  memo.txt        3장  파일 내용 보기
  fruits.txt      4장  정렬과 중복 세기
  students.csv    4장  열 잘라 보기
  logs/           4장  로그에서 찾기 (access.log, app.log)
  docs/           2장  복사·이동 연습, 4장 find 연습
""")

write("memo.txt", """오늘 할 일
1. 리눅스 터미널 열기
2. pwd, ls, cd 연습하기
3. 실습 폴더 정리하기
4. 로그 파일에서 ERROR 찾기
5. 셸 스크립트 하나 만들기
""")

fruits = ["apple", "banana", "cherry", "apple", "grape", "banana", "apple",
          "melon", "cherry", "kiwi", "banana", "apple"]
write("fruits.txt", "\n".join(fruits) + "\n")

students = [("김민준", 1, 88), ("이서연", 2, 95), ("박도윤", 1, 72), ("최지우", 3, 91),
            ("정하준", 2, 64), ("강서윤", 3, 83), ("조은우", 1, 97), ("윤지아", 2, 79)]
write("students.csv", "이름,반,점수\n" + "".join(f"{n},{c},{s}\n" for n, c, s in students))

# 웹 서버 접속 기록 (nginx 와 같은 모양) 40줄
ips = ["192.168.0.11", "192.168.0.12", "192.168.0.15", "10.0.0.7", "203.0.113.50"]
paths = ["/", "/index.html", "/login", "/board", "/board/3", "/api/posts", "/favicon.ico", "/admin"]
lines = []
for i in range(40):
    ip = random.choices(ips, weights=[5, 3, 2, 2, 1])[0]
    path = random.choices(paths, weights=[3, 4, 4, 4, 4, 3, 2, 1])[0]
    status = 404 if path == "/favicon.ico" else (403 if path == "/admin" else random.choice([200, 200, 200, 304, 500]))
    size = 0 if status in (304,) else random.randint(200, 5200)
    method = "POST" if path == "/login" or (path == "/api/posts" and random.random() < 0.5) else "GET"
    if method == "POST" and status == 304:  # POST 에는 304(바뀐 것 없음) 가 어울리지 않는다
        status, size = 201, 120
    t = f"01/Dec/2026:09:{i // 4 + 10:02d}:{(i * 13) % 60:02d} +0900"
    lines.append(f'{ip} - - [{t}] "{method} {path} HTTP/1.1" {status} {size}')
write("logs/access.log", "\n".join(lines) + "\n")

levels = ["INFO"] * 6 + ["WARN"] * 2 + ["ERROR"]
msgs = {
    "INFO": ["서버 시작", "사용자 로그인 성공", "게시글 목록 조회", "게시글 저장", "캐시 갱신"],
    "WARN": ["응답이 느림 (1200ms)", "로그인 3회 실패", "디스크 사용량 80%"],
    "ERROR": ["DB 연결 실패", "파일을 찾을 수 없음: upload/7.png", "요청 처리 중 예외 발생"],
}
app = []
for i in range(30):
    lv = random.choice(levels)
    app.append(f"2026-12-01 10:{i:02d}:{random.randint(0, 59):02d} [{lv:<5}] {random.choice(msgs[lv])}")
write("logs/app.log", "\n".join(app) + "\n")

write("docs/report_2025.txt", "2025년 보고서\n")
write("docs/report_2026.txt", "2026년 보고서\n")
write("docs/notes.md", "# 메모\n리눅스 공부 메모\n")
write("docs/images/logo.png", "")      # 빈 파일 (이름만 연습용)
write("docs/images/photo.jpg", "")
