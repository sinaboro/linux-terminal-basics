"""교안의 실행 결과를 실제 Ubuntu 컨테이너의 대화형 bash 에서 만들어 원고에 채운다.

    docker build -t linux-lab lab
    docker build -t linux-lab-rec tools/rec        # 위 이미지 + tmux (기록용)
    python tools/run_sessions.py                   # 모든 장
    python tools/run_sessions.py ch02 ch04         # 몇 장만

진짜 터미널과 똑같은 화면을 얻으려고 tmux 안의 bash 에 키를 보내고 화면을 읽는다.
(프롬프트, command-not-found 안내, history 번호, 비밀번호를 칠 때 안 보이는 것까지 실제와 같다)

tools/sessions/chNN.txt 의 형식
    ### 이름        결과 상자 하나 (원고의 <!-- run: chNN/이름 --> 아래 ```text 상자에 들어간다)
    $ 명령          쳐서 실행하고 프롬프트가 돌아올 때까지 기다린다
    < 글            실행 중인 프로그램에 글을 치고 Enter (비밀번호, read 입력 등)
    ^ 키            tmux 키 이름을 보낸다 (예: ^ C-c, ^ C-d, ^ Escape)
    @ 이름          지금 화면을 tools/out/screens/이름.ans 로 저장 (make_figures.py 가 그림으로 그린다)
    % 칸 줄         창 크기 바꾸기 (화면 그림을 찍기 전에)
    ! 명령          결과 상자에 남기지 않는 준비 작업 (앞에 빈칸을 붙여 history 에도 남지 않는다)
    = 글            Enter 없이 글자만 친다 (편집기 안에서)
    & 명령          화면 밖(다른 터미널)에서 명령을 실행한다 (tail -f 실습 등)
    ~ 초            그 시간만큼 기다린다

첫 줄이 "#! systemd" 이면 systemd 가 도는 컨테이너(tools/rec-systemd)에서 실행한다.
장 하나는 컨테이너 하나에서 위에서 아래로 차례대로 실행된다.
컨테이너 안 저장소 위치는 ~/linux-terminal-basics (학생이 0장에서 git clone 한 것과 같은 자리).
"""

import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SESS = ROOT / "tools" / "sessions"
OUT = ROOT / "tools" / "out"
GUIDE = ROOT / "docs" / "guide"
WIDTH = 92                      # PDF 코드 상자에 한 줄로 들어가는 폭
PROMPT = re.compile(r"^\S+@\S+:.*[$#] ?$")
PAGER = re.compile(r"\(END\)|^:$|^lines \d+-\d+|press RETURN")


class Term:
    def __init__(self, name, systemd=False):
        self.c = f"lab-rec-{name}"
        subprocess.run(["docker", "rm", "-f", self.c], capture_output=True)
        if systemd:  # WSL·EC2 처럼 systemd 가 도는 컨테이너 (systemctl 실습용)
            cmd = ["docker", "run", "-d", "--name", self.c, "-h", "mypc", "-v", f"{ROOT}:/mnt/repo:ro",
                   "--privileged", "--cgroupns=host", "-v", "/sys/fs/cgroup:/sys/fs/cgroup:rw", "linux-lab-sysd"]
        else:
            cmd = ["docker", "run", "-d", "--name", self.c, "-h", "mypc", "-v", f"{ROOT}:/mnt/repo:ro",
                   "linux-lab-rec", "sleep", "infinity"]
        subprocess.run(cmd, check=True, capture_output=True, env={**os.environ, "MSYS_NO_PATHCONV": "1"})
        if systemd:
            time.sleep(6)
        # Windows 폴더를 붙여 넣으면 모든 파일에 실행 권한(x)이 붙는다 → git clone 한 것과 같게 고친다
        self.sh("cp -r /mnt/repo ~/linux-terminal-basics; cd ~/linux-terminal-basics; rm -rf .git tools/out; "
                "find . -type d -exec chmod 755 {} +; find . -type f -exec chmod 644 {} +; "
                "chmod 755 examples/*.sh 2>/dev/null; touch -d '2026-12-01 09:00' $(find . -type f)")
        self.tmux("new-session", "-d", "-s", "t", "-x", str(WIDTH), "-y", "50")
        self.tmux("set-option", "-g", "history-limit", "50000")
        self.wait_prompt()

    def sh(self, cmd, user="hong"):
        return subprocess.run(["docker", "exec", "-u", user, "-w", "/home/hong", self.c, "bash", "-lc", cmd],
                              capture_output=True).stdout.decode("utf-8", "replace")

    def tmux(self, *args):
        return subprocess.run(["docker", "exec", "-u", "hong", "-e", "USER=hong", "-e", "LOGNAME=hong",
                               "-w", "/home/hong", self.c, "tmux", *args],
                              capture_output=True).stdout.decode("utf-8", "replace")

    def screen(self, full=False):
        args = ["capture-pane", "-p", "-J", "-t", "t"] + (["-S", "-"] if full else [])
        return self.tmux(*args)

    def lines(self, full=False):
        ls = [l.rstrip() for l in self.screen(full).split("\n")]
        while ls and not ls[-1]:
            ls.pop()
        return ls

    def wait_prompt(self, timeout=180):
        end = time.time() + timeout
        time.sleep(0.25)
        while time.time() < end:
            ls = self.lines()
            if ls and PROMPT.match(ls[-1] + " "):
                return
            # pager(less)에서 멈춰 있으면 학생처럼 q 를 눌러 빠져나온다 (systemctl status, apt show 등)
            if ls and PAGER.search(ls[-1]):
                self.key("q")
            time.sleep(0.25)
        print("   ! 프롬프트를 기다리다 시간 초과:", (self.lines() or [""])[-1])

    def wait_stable(self, quiet=1.0, timeout=60):
        end, last, since = time.time() + timeout, None, time.time()
        while time.time() < end:
            s = self.screen()
            if s != last:
                last, since = s, time.time()
            elif time.time() - since >= quiet:
                return
            time.sleep(0.2)

    def type(self, text, enter=True):
        self.tmux("send-keys", "-t", "t", "-l", text)
        if enter:
            self.tmux("send-keys", "-t", "t", "Enter")

    def key(self, name):
        self.tmux("send-keys", "-t", "t", name)

    def clear(self):
        self.type(" clear")
        self.wait_prompt()
        self.tmux("clear-history", "-t", "t")

    def close(self):
        subprocess.run(["docker", "rm", "-f", self.c], capture_output=True)


def run(name):
    rows = (SESS / f"{name}.txt").read_text(encoding="utf-8").splitlines()
    t = Term(name, systemd=rows[0].strip() == "#! systemd")
    blocks, cur = {}, None

    def save():
        if cur:
            text = "\n".join(l for l in t.lines(full=True) if l != "~")   # pager 가 남긴 빈 줄 표시(~)는 뺀다
            text = re.sub(r"\n\S+@\S+:[^\n]*[$#]$", "", text)  # 끝에 남은 빈 프롬프트는 뺀다
            blocks[cur] = text

    try:
        for i, raw in enumerate(rows):
            if not raw.strip() or raw.startswith("#!"):
                continue
            tag, body = raw[:1], raw[2:]
            nxt = next((r for r in rows[i + 1:] if r.strip()), "")
            if tag == "#":
                save()
                cur = raw[4:].strip()
                t.clear()
            elif tag == "$":
                # {pgrep:이름} → 그 프로그램의 실제 PID 로 바꿔서 친다 (kill 실습)
                body = re.sub(r"\{pgrep:(\w+)\}", lambda m: t.sh(f"pgrep -n {m.group(1)}").strip(), body)
                t.type(body)
                if nxt.startswith(("<", "^", "~", "@", "%", "=", "&")):
                    t.wait_stable()
                else:
                    t.wait_prompt()
            elif tag == "<":
                t.type(body)
                if nxt.startswith(("<", "^", "~", "@", "%", "=", "&")):
                    t.wait_stable()
                else:
                    t.wait_prompt()
            elif tag == "^":
                t.key(body)
                if nxt.startswith(("<", "^", "~", "@", "%", "=", "&")):
                    t.wait_stable(0.6)
                else:
                    t.wait_prompt()
            elif tag == "@":  # 지금 화면을 그림용으로 저장 (색 포함)
                (OUT / "screens").mkdir(parents=True, exist_ok=True)
                scr = t.tmux("capture-pane", "-p", "-e", "-t", "t")
                (OUT / "screens" / f"{body.strip()}.ans").write_text(scr, encoding="utf-8")
            elif tag == "%":  # 창 크기 바꾸기: % 칸 줄
                w, h = body.split()
                t.tmux("resize-window", "-t", "t", "-x", w, "-y", h)
                time.sleep(0.3)
            elif tag == "=":  # Enter 없이 글자만 친다 (편집기 안에서)
                t.type(body, enter=False)
                t.wait_stable(0.5)
            elif tag == "&":  # 다른 터미널에서 친 것처럼, 화면 밖에서 명령 실행
                t.sh(body)
            elif tag == "~":
                time.sleep(float(body))
            elif tag == "!":
                t.type(" " + body)
                t.wait_prompt()
                t.clear()
        save()
    finally:
        t.close()
    OUT.mkdir(exist_ok=True)
    (OUT / f"{name}.json").write_text(json.dumps(blocks, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{name}: 결과 상자 {len(blocks)}개")
    return blocks


RUN = re.compile(r"(<!-- run: (\w+)/([\w\-]+) -->)\n\n```text\n(.*?)```", re.DOTALL)


def fill_manuscripts(results):
    used = set()
    for md in sorted(GUIDE.glob("*.md")):
        text = md.read_text(encoding="utf-8")

        def fill(m):
            ch, key = m.group(2), m.group(3)
            used.add(f"{ch}/{key}")
            if ch not in results:
                return m.group(0)
            if key not in results[ch]:
                print(f"  ! {md.name}: {ch}/{key} 결과가 없습니다")
                return m.group(0)
            return f"{m.group(1)}\n\n```text\n{results[ch][key]}\n```"

        new = RUN.sub(fill, text)
        if new != text:
            md.write_text(new, encoding="utf-8")
            print("  원고 갱신:", md.name)
    return used


def main():
    names = sys.argv[1:] or sorted(p.stem for p in SESS.glob("ch*.txt"))
    results = {n: run(n) for n in names}
    for p in OUT.glob("ch*.json"):  # 이미 만들어 둔 다른 장 결과도 함께 채운다
        results.setdefault(p.stem, json.loads(p.read_text(encoding="utf-8")))
    used = fill_manuscripts(results)
    for n in names:
        for k in results[n]:
            if f"{n}/{k}" not in used:
                print(f"  (원고에서 쓰지 않은 결과: {n}/{k})")


if __name__ == "__main__":
    main()
