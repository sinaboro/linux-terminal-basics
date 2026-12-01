"""교안 그림을 만든다.

    pip install matplotlib pillow
    python tools/make_figures.py          → docs/images/fig_*.png (개념 그림), term_*.png (터미널 화면)

- fig_* : 개념 그림. 그림마다 함수 하나. 글씨를 고치려면 함수의 문자열만 바꾸고 다시 실행한다.
- term_*: run_sessions.py 가 실제 컨테이너에서 저장한 화면(tools/out/screens/*.ans, 색 포함)을
          Windows 터미널처럼 그린다. 화면을 바꾸려면 sessions 를 고쳐 run_sessions.py 부터 다시 돌린다.
고정폭 글꼴은 한글이 들어 있는 D2Coding 을 쓴다 (환경 변수 D2CODING_DIR 또는 tools/fonts 에서 찾음).
"""

import glob
import os
import re
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "images"
SCREENS = ROOT / "tools" / "out" / "screens"
OUT.mkdir(parents=True, exist_ok=True)

plt.rcParams["font.family"] = ["Malgun Gothic", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

D2 = None
for d in [os.environ.get("D2CODING_DIR", ""), str(ROOT / "tools" / "fonts")]:
    hits = sorted(glob.glob(os.path.join(d, "**", "D2Coding*.ttf"), recursive=True)) if d else []
    if hits:
        D2 = next((h for h in hits if "bold" not in h.lower()), hits[0])
        font_manager.fontManager.addfont(D2)
        break
MONO = "D2Coding" if D2 else "Consolas"

NAVY, BLUE, GREEN, ORANGE, RED, PURPLE, GREY = ("#1f3a5f", "#2b6cb0", "#2f8f6b", "#e8890c", "#c0392b",
                                                "#7d3c98", "#6b7280")
LIGHT = {"navy": "#e8eef6", "blue": "#e3eefa", "green": "#e3f4ec", "orange": "#fdf0dc",
         "red": "#fbe5e2", "purple": "#f1e6f6", "grey": "#f1f2f4", "dark": "#1e1e1e"}
EDGE = {"navy": NAVY, "blue": BLUE, "green": GREEN, "orange": ORANGE, "red": RED,
        "purple": PURPLE, "grey": GREY, "dark": "#1e1e1e"}


# ============================================================ 그리기 도구
def canvas(w, h):
    fig = plt.figure(figsize=(w / 2.54 * 1.25, h / 2.54 * 1.25), dpi=200)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, w)
    ax.set_ylim(0, h)
    ax.axis("off")
    return fig, ax


def save(fig, name):
    fig.savefig(OUT / f"{name}.png", dpi=200, facecolor="white")
    plt.close(fig)
    print("그림:", name)


def box(ax, x, y, w, h, s="", color="blue", size=11, bold=False, fill=True, round_=0.25,
        tcolor=None, ls="-", lw=1.6, mono=False):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={round_}",
                                facecolor=LIGHT[color] if fill else "white", edgecolor=EDGE[color],
                                linewidth=lw, linestyle=ls))
    if s:
        ax.text(x + w / 2, y + h / 2, s, ha="center", va="center", fontsize=size,
                fontweight="bold" if bold else "normal", color=tcolor or "#1f2937", linespacing=1.35,
                family=MONO if mono else None)


def text(ax, x, y, s, size=10, color="#1f2937", bold=False, ha="center", va="center", mono=False, **kw):
    ax.text(x, y, s, ha=ha, va=va, fontsize=size, color=color, fontweight="bold" if bold else "normal",
            linespacing=1.4, family=MONO if mono else None, **kw)


def arrow(ax, x1, y1, x2, y2, color=NAVY, label="", lsize=10, loff=(0, 0.3), rad=0.0, lw=1.8, ls="-"):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>", mutation_scale=16, color=color,
                                 linewidth=lw, connectionstyle=f"arc3,rad={rad}", linestyle=ls,
                                 shrinkA=2, shrinkB=2))
    if label:
        ax.text((x1 + x2) / 2 + loff[0], (y1 + y2) / 2 + loff[1], label, ha="center", va="center",
                fontsize=lsize, color=color, fontweight="bold",
                bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none"))


def term_box(ax, x, y, w, h, lines, size=11):
    """그림 안의 작은 터미널 (검은 바탕)"""
    box(ax, x, y, w, h, "", "dark", round_=0.2)
    for i, (s, c) in enumerate(lines):
        text(ax, x + 0.4, y + h - 0.55 - i * 0.62, s, size, c, ha="left", mono=True)


def brace(ax, x1, x2, y, label, color, size=10, up=False, sub=""):
    """x1~x2 아래(또는 위)에 괄호 선과 설명"""
    d = 0.25 if up else -0.25
    ax.plot([x1, x1, x2, x2], [y, y + d, y + d, y], color=color, lw=1.6)
    ax.plot([(x1 + x2) / 2] * 2, [y + d, y + d * 2.2], color=color, lw=1.6)
    text(ax, (x1 + x2) / 2, y + d * 4.2, label, size, color, True)
    if sub:
        text(ax, (x1 + x2) / 2, y + d * 6.8, sub, size - 1.5, "#374151")


# ============================================================ 개념 그림
def fig_overview():
    fig, ax = canvas(26, 9.5)
    box(ax, 0.4, 0.5, 11.6, 8.5, "", "blue")
    text(ax, 6.2, 8.4, "내 PC (Windows)", 13, BLUE, True)
    box(ax, 1.2, 1.2, 10, 6.2, "", "green")
    text(ax, 6.2, 6.85, "WSL  -  Ubuntu 리눅스", 12, GREEN, True)
    term_box(ax, 1.8, 1.8, 8.8, 4.3, [("hong@mypc:~$ ls", "#e5e5e5"), ("linux-lab", "#6fa8ff"),
                                      ("hong@mypc:~$ cd linux-lab", "#e5e5e5"),
                                      ("hong@mypc:~/linux-lab$", "#e5e5e5")], 11)
    text(ax, 6.2, 1.45, "이 과정에서 연습하는 곳", 9.5, GREEN)
    arrow(ax, 12.3, 4.7, 14.3, 4.7, NAVY, "같은 명령", 10, (0, 0.45))
    for i, (t, sub, c) in enumerate([("클라우드 서버", "AWS EC2 · Ubuntu", "orange"),
                                     ("Docker 컨테이너", "속은 리눅스", "blue"),
                                     ("GitHub Actions", "리눅스 가상 머신에서 실행", "purple")]):
        y = 6.6 - i * 2.75
        box(ax, 14.6, y, 11, 2.2, "", c)
        text(ax, 20.1, y + 1.45, t, 12, EDGE[c], True)
        text(ax, 20.1, y + 0.65, sub, 10)
    save(fig, "fig_overview")


def fig_shell():
    fig, ax = canvas(26, 7.5)
    box(ax, 0.5, 2.5, 4.5, 2.6, "나\n(키보드)", "grey", 12, True)
    box(ax, 6.8, 0.6, 18.6, 6.4, "", "navy", fill=False, ls="--")
    text(ax, 16.1, 6.45, "터미널 창 (Windows 터미널, Ubuntu 앱)", 11, NAVY, True)
    box(ax, 7.6, 1.4, 7.4, 4.4, "셸 (bash)\n\n명령을 읽고\n알맞은 프로그램을 실행", "green", 11.5)
    box(ax, 17.6, 3.9, 7.0, 1.6, "ls 프로그램", "blue", 11, mono=False)
    box(ax, 17.6, 1.6, 7.0, 1.6, "date 프로그램", "blue", 11)
    arrow(ax, 5.1, 4.3, 7.5, 4.3, NAVY, "ls Enter", 10, (0, 0.4))
    arrow(ax, 15.1, 4.7, 17.5, 4.7, GREEN, "실행", 9.5, (0, 0.35))
    arrow(ax, 17.5, 2.4, 15.1, 2.4, BLUE, "결과 글자", 9.5, (0, -0.4))
    arrow(ax, 7.5, 2.6, 5.1, 2.6, NAVY, "화면에 출력", 10, (0, -0.4))
    save(fig, "fig_shell")


def mono_line(ax, x0, y, s, fs, color="#e5e5e5", pad=0.6, dark=True, bold=False):
    """고정폭 한 줄을 그리고 글자 한 칸의 폭(그림 좌표)을 돌려준다. (1 좌표 = 1.25/2.54 인치)"""
    cw = fs * 0.5 / (72 * 1.25 / 2.54)
    if dark:
        box(ax, x0 - pad, y - fs / 50, len(s) * cw + pad * 2, fs / 25, "", "dark", round_=0.2)
    text(ax, x0, y, s, fs, color, bold, ha="left", mono=True)
    return cw


def fig_prompt():
    fig, ax = canvas(24, 6)
    s = "hong@mypc:~/linux-lab$"
    x0 = 6.4
    cw = mono_line(ax, x0, 4.1, s, 32)
    parts = [(0, 4, "사용자", "누가", BLUE), (4, 9, "@ 컴퓨터", "어느 컴퓨터에서", GREEN),
             (9, 21, ": 지금 디렉터리", "어디에 있나 (~ = 홈)", ORANGE), (21, 22, "$", "명령을 기다림", RED)]
    for a, b, lab, sub, c in parts:
        brace(ax, x0 + a * cw + 0.03, x0 + b * cw - 0.03, 3.2, lab, c, 11, sub=sub)
    save(fig, "fig_prompt")


def fig_command():
    fig, ax = canvas(24, 6.4)
    s = "ls -l -a  linux-lab"
    x0 = 6.5
    cw = mono_line(ax, x0, 4.0, s, 38)
    for a, b, lab, sub, c in [(0, 2, "명령 이름", "무엇을", BLUE), (3, 8, "옵션", "어떻게 (- 로 시작)", GREEN),
                              (10, 19, "인자", "무엇에 대해", ORANGE)]:
        brace(ax, x0 + a * cw + 0.03, x0 + b * cw - 0.03, 3.05, lab, c, 12, sub=sub)
    text(ax, 12, 5.85, "사이는 빈칸으로 나눈다   ·   ls -l -a  =  ls -la", 11, NAVY, True)
    save(fig, "fig_command")


def fig_tree():
    fig, ax = canvas(26, 11)
    box(ax, 11.6, 9.4, 2.8, 1.1, "/", "navy", 15, True, mono=True)
    tops = [("home", 2.0), ("etc", 6.6), ("var", 10.6), ("tmp", 14.6), ("usr", 18.6), ("root", 22.6)]
    for name, x in tops:
        box(ax, x, 6.9, 2.6, 1.0, name, "blue", 12, True, mono=True)
        arrow(ax, 13.0, 9.35, x + 1.3, 7.95, GREY, lw=1.2)
    box(ax, 2.0, 4.4, 2.6, 1.0, "hong", "green", 12, True, mono=True)
    arrow(ax, 3.3, 6.85, 3.3, 5.45, GREY, lw=1.2)
    box(ax, 0.5, 1.8, 3.6, 1.0, "linux-lab", "green", 11, mono=True)
    box(ax, 4.5, 1.8, 3.2, 1.0, ".bashrc", "green", 11, mono=True)
    arrow(ax, 3.0, 4.35, 2.3, 2.85, GREY, lw=1.2)
    arrow(ax, 3.6, 4.35, 6.1, 2.85, GREY, lw=1.2)
    box(ax, 10.6, 4.4, 2.6, 1.0, "log", "blue", 11, mono=True)
    arrow(ax, 11.9, 6.85, 11.9, 5.45, GREY, lw=1.2)
    box(ax, 18.6, 4.4, 2.6, 1.0, "bin", "blue", 11, mono=True)
    arrow(ax, 19.9, 6.85, 19.9, 5.45, GREY, lw=1.2)
    text(ax, 3.3, 0.9, "~ (홈) = /home/hong", 11, GREEN, True)
    text(ax, 7.9, 6.2, "설정 파일", 9.5, GREY)
    text(ax, 11.9, 3.7, "/var/log\n로그", 9.5, GREY)
    text(ax, 15.9, 6.2, "임시 파일", 9.5, GREY)
    text(ax, 19.9, 3.7, "/usr/bin\n명령 프로그램", 9.5, GREY)
    text(ax, 23.9, 6.2, "관리자 홈", 9.5, GREY)
    save(fig, "fig_tree")


def fig_ls_l():
    fig, ax = canvas(26, 6.5)
    s = "-rw-r--r-- 1 hong hong  176 Dec  1 09:29 memo.txt"
    x0 = 3.2
    cw = mono_line(ax, x0, 4.3, s, 26)
    for a, b, lab, sub, c in [(0, 10, "종류·권한", "- 파일, d 디렉터리 (5장)", BLUE), (11, 12, "링크", "", GREY),
                              (13, 17, "주인", "", GREEN), (18, 22, "그룹", "", GREEN),
                              (24, 27, "크기", "바이트", ORANGE), (28, 40, "고친 시각", "", PURPLE),
                              (41, 49, "이름", "", RED)]:
        brace(ax, x0 + a * cw + 0.03, x0 + b * cw - 0.03, 3.5, lab, c, 10, sub=sub)
    save(fig, "fig_ls_l")


def fig_path():
    fig, ax = canvas(26, 9)
    nodes = {"/": (12.5, 7.8), "home": (12.5, 6.0), "hong": (12.5, 4.2), "linux-lab": (8.0, 2.4),
             "docs": (5.0, 0.6), "logs": (11.0, 0.6)}
    for n, (x, y) in nodes.items():
        box(ax, x - 1.4, y - 0.45, 2.8, 0.9, n, "green" if n in ("logs",) else "blue", 11, n == "logs", mono=True)
    for a, b in [("/", "home"), ("home", "hong"), ("hong", "linux-lab"), ("linux-lab", "docs"),
                 ("linux-lab", "logs")]:
        (x1, y1), (x2, y2) = nodes[a], nodes[b]
        ax.plot([x1, x2], [y1 - 0.45, y2 + 0.45], color=GREY, lw=1.2)
    text(ax, 11.0, -0.15, "지금 여기", 9.5, GREEN, True)
    box(ax, 15.6, 5.6, 10.0, 2.6, "", "orange")
    text(ax, 20.6, 7.6, "절대 경로  (/ 에서 출발)", 11.5, ORANGE, True)
    text(ax, 20.6, 6.4, "/home/hong/linux-lab/docs", 11.5, mono=True)
    box(ax, 15.6, 1.4, 10.0, 3.4, "", "green")
    text(ax, 20.6, 4.2, "상대 경로  (지금 위치에서 출발)", 11.5, GREEN, True)
    text(ax, 20.6, 3.1, "../docs", 11.5, mono=True)
    text(ax, 20.6, 2.1, ".. = 한 단계 위 (linux-lab)", 9.5, "#374151")
    arrow(ax, 11.0, 1.1, 8.6, 2.0, GREEN, rad=-0.3, lw=1.6)
    arrow(ax, 7.4, 2.0, 5.4, 1.1, GREEN, rad=-0.3, lw=1.6)
    save(fig, "fig_path")


def fig_vim_modes():
    fig, ax = canvas(24, 6.5)
    box(ax, 1.0, 1.3, 8.0, 4.0, "명령 모드\n\n(처음 열린 상태)\n:wq  저장하고 나가기\n:q!  버리고 나가기", "blue", 11)
    box(ax, 15.0, 1.3, 8.0, 4.0, "입력 모드\n\n아래에 -- INSERT --\n글자를 칠 수 있다", "green", 11)
    arrow(ax, 9.1, 4.0, 14.9, 4.0, GREEN, "i  를 누른다", 11, (0, 0.45))
    arrow(ax, 14.9, 2.4, 9.1, 2.4, BLUE, "Esc  를 누른다", 11, (0, -0.45))
    save(fig, "fig_vim_modes")


def fig_pipe():
    fig, ax = canvas(26, 6)
    cmds = [("cat logs/access.log", "40줄"), ("grep 500", "500 이 든 줄만"), ("wc -l", "줄 수 세기")]
    for i, (c, sub) in enumerate(cmds):
        x = 0.6 + i * 8.6
        box(ax, x, 2.3, 7.0, 1.6, c, "blue", 12, True, mono=True)
        text(ax, x + 3.5, 1.6, sub, 10, "#374151")
        if i:
            arrow(ax, x - 1.5, 3.1, x - 0.1, 3.1, ORANGE, "|", 16, (0, 0.55))
    text(ax, 13, 5.2, "앞 명령의 출력이  |  를 지나 뒤 명령의 입력이 된다", 12, NAVY, True)
    term_box(ax, 18.0, 0.1, 7.6, 1.1, [("7", "#e5e5e5")], 12)
    save(fig, "fig_pipe")


def fig_redirect():
    fig, ax = canvas(26, 8)
    box(ax, 9.0, 2.6, 8.0, 2.8, "명령\n(예: ls)", "blue", 13, True)
    box(ax, 0.5, 3.3, 5.6, 1.4, "키보드", "grey", 11)
    arrow(ax, 6.2, 4.0, 8.9, 4.0, GREY, "표준 입력 (0)", 9.5, (0, 0.45))
    box(ax, 20.0, 5.6, 5.6, 1.4, "화면", "grey", 11)
    box(ax, 20.0, 1.0, 5.6, 1.4, "화면", "grey", 11)
    arrow(ax, 17.1, 4.8, 19.9, 6.3, GREEN, "표준 출력 (1)", 9.5, (0, 0.45))
    arrow(ax, 17.1, 3.2, 19.9, 1.7, RED, "표준 오류 (2)", 9.5, (0, -0.45))
    text(ax, 22.8, 7.5, ">  파일  로 바꾸면 파일로", 10, GREEN, True)
    text(ax, 22.8, 0.4, "2>  파일  로 바꾸면 파일로", 10, RED, True)
    text(ax, 3.3, 2.6, "<  파일  로 바꾸면 파일에서", 10, GREY, True)
    save(fig, "fig_redirect")


def fig_permission():
    fig, ax = canvas(26, 7.5)
    s = "-rwxr-xr--"
    x0 = 4.0
    cw = 60 * 0.5 / (72 * 1.25 / 2.54)
    for a, b, c in [(0, 1, "grey"), (1, 4, "blue"), (4, 7, "green"), (7, 10, "orange")]:
        box(ax, x0 + a * cw + 0.04, 3.7, (b - a) * cw - 0.08, 1.6, "", c, round_=0.15)
    for i, ch in enumerate(s):  # 칸마다 가운데에 그린다 (색 상자 안에 꼭 맞게)
        text(ax, x0 + (i + 0.5) * cw, 4.5, ch, 50, "#1f2937", True, mono=True)
    for a, b, lab, sub, c in [(0, 1, "종류", "- 파일\nd 디렉터리", GREY), (1, 4, "주인 (u)", "user", BLUE),
                              (4, 7, "그룹 (g)", "group", GREEN), (7, 10, "다른 사람 (o)", "others", ORANGE)]:
        brace(ax, x0 + a * cw + 0.05, x0 + b * cw - 0.05, 3.6, lab, c, 11, sub=sub)
    text(ax, 15.0, 6.0, "r  읽기 (read)", 12, NAVY, True, ha="left")
    text(ax, 15.0, 5.0, "w  쓰기 (write)", 12, NAVY, True, ha="left")
    text(ax, 15.0, 4.0, "x  실행 (execute)", 12, NAVY, True, ha="left")
    text(ax, 15.0, 3.0, "-  권한 없음", 12, GREY, True, ha="left")
    save(fig, "fig_permission")


def fig_chmod_num():
    fig, ax = canvas(26, 7.5)
    for i, (ch, n) in enumerate([("r", 4), ("w", 2), ("x", 1)]):
        box(ax, 1.0 + i * 2.4, 4.6, 2.0, 1.4, ch, "blue", 18, True, mono=True)
        text(ax, 2.0 + i * 2.4, 4.1, f"= {n}", 12, BLUE, True)
    text(ax, 4.5, 6.8, "글자마다 정해진 숫자", 11, NAVY, True)
    rows = [("rwx", "4+2+1", "7", "주인"), ("r-x", "4+0+1", "5", "그룹"), ("r-x", "4+0+1", "5", "다른 사람")]
    for i, (p, calc, n, who) in enumerate(rows):
        y = 5.6 - i * 1.5
        box(ax, 9.6, y - 0.55, 3.2, 1.1, p, ["blue", "green", "orange"][i], 14, True, mono=True)
        text(ax, 14.6, y, calc, 13, "#374151", mono=True)
        text(ax, 17.0, y, "=", 13)
        text(ax, 18.2, y, n, 18, NAVY, True, mono=True)
        text(ax, 20.5, y, who, 11, GREY, ha="left")
    box(ax, 9.6, 0.4, 13.0, 1.2, "chmod 755 파일   =   rwxr-xr-x", "navy", 13, True, mono=True)
    save(fig, "fig_chmod_num")


def fig_apt():
    fig, ax = canvas(26, 7)
    box(ax, 0.5, 1.6, 7.5, 3.8, "Ubuntu 저장소\n(인터넷)\n\n수만 개의 패키지", "orange", 11.5)
    box(ax, 10.5, 1.6, 5.4, 3.8, "apt", "blue", 16, True, mono=True)
    box(ax, 18.4, 1.6, 7.1, 3.8, "내 리눅스\n\n/usr/bin/tree\n설명서, 설정 파일", "green", 11.5)
    arrow(ax, 10.4, 4.6, 8.1, 4.6, BLUE, "apt update", 10, (0, 0.45))
    text(ax, 9.25, 3.65, "목록 새로 받기", 8.5, GREY)
    arrow(ax, 8.1, 2.4, 10.4, 2.4, ORANGE, "내려받기", 10, (0, -0.45))
    arrow(ax, 16.0, 3.5, 18.3, 3.5, GREEN, "apt install", 10, (0, 0.45))
    save(fig, "fig_apt")


def fig_path_env():
    fig, ax = canvas(26, 8)
    term_box(ax, 0.5, 5.6, 8.0, 1.8, [("hong@mypc:~$ tree", "#e5e5e5"), ("", "#e5e5e5")], 12)
    text(ax, 4.5, 4.9, "tree 라는 프로그램은 어디에?", 10.5, NAVY, True)
    dirs = ["/usr/local/sbin", "/usr/local/bin", "/usr/sbin", "/usr/bin", "/sbin", "/bin"]
    text(ax, 17.6, 7.5, "PATH 에 적힌 디렉터리를 앞에서부터 차례로 찾는다", 11, NAVY, True)
    for i, d in enumerate(dirs):
        x = 10.0 + (i % 3) * 5.3
        y = 5.6 - (i // 3) * 2.2
        found = d == "/usr/bin"
        box(ax, x, y, 4.8, 1.2, d, "green" if found else "grey", 10.5, found, mono=True)
        text(ax, x + 2.4, y - 0.4, "찾았다 → 실행" if found else "없음", 9, GREEN if found else GREY, found)
    arrow(ax, 8.6, 6.3, 9.9, 6.2, NAVY)
    text(ax, 13, 0.6, "어디에도 없으면  →  command not found", 11, RED, True)
    save(fig, "fig_path_env")


def fig_port():
    fig, ax = canvas(26, 8)
    box(ax, 0.5, 2.0, 6.6, 3.6, "내 브라우저\n또는 curl", "grey", 12)
    box(ax, 10.0, 0.5, 15.5, 6.8, "", "blue")
    text(ax, 17.75, 6.7, "서버 한 대  (IP 주소 예: 203.0.113.10)", 12, BLUE, True)
    for i, (port, name, c) in enumerate([("22", "ssh", "purple"), ("80", "웹 서버 (nginx)", "green"),
                                         ("5432", "PostgreSQL", "orange")]):
        y = 4.9 - i * 1.9
        box(ax, 11.0, y, 3.2, 1.3, port, c, 14, True, mono=True)
        box(ax, 15.2, y, 9.3, 1.3, name, c, 11.5, fill=False)
        text(ax, 14.7, y + 0.65, "→", 12)
    arrow(ax, 7.2, 3.7, 10.9, 3.7, GREEN, "IP:80", 10.5, (0, 0.45))
    text(ax, 3.8, 1.2, "주소 = IP (어느 컴퓨터)\n포트 = 번호 (어느 프로그램)", 9.5, NAVY)
    save(fig, "fig_port")


def fig_ssh_key():
    fig, ax = canvas(26, 8)
    box(ax, 0.5, 0.6, 10.5, 6.6, "", "blue")
    text(ax, 5.75, 6.6, "내 PC", 12.5, BLUE, True)
    box(ax, 1.3, 3.6, 8.9, 1.8, "개인 키  ~/.ssh/id_ed25519\n(절대 남에게 주지 않는다)", "red", 10.5)
    box(ax, 1.3, 1.2, 8.9, 1.8, "공개 키  ~/.ssh/id_ed25519.pub\n(나눠 줘도 된다)", "green", 10.5)
    box(ax, 15.0, 0.6, 10.5, 6.6, "", "orange")
    text(ax, 20.25, 6.6, "서버", 12.5, ORANGE, True)
    box(ax, 15.8, 1.2, 8.9, 1.8, "~/.ssh/authorized_keys\n(공개 키 목록)", "green", 10.5)
    box(ax, 15.8, 3.6, 8.9, 1.8, "열쇠가 맞으면\n비밀번호 없이 로그인", "orange", 10.5)
    arrow(ax, 10.3, 2.1, 15.7, 2.1, GREEN, "① ssh-copy-id 로 한 번 복사", 10, (0, 0.45))
    arrow(ax, 10.3, 4.5, 15.7, 4.5, RED, "② ssh 접속: 개인 키로 증명", 10, (0, 0.45))
    save(fig, "fig_ssh_key")


def fig_script():
    fig, ax = canvas(26, 7.5)
    lines = [("#!/bin/bash", "#7ec699"), ('name="hong"', "#e5e5e5"), ('echo "안녕, $name"', "#e5e5e5")]
    term_box(ax, 0.6, 3.2, 9.6, 2.6, lines, 13)
    text(ax, 5.4, 6.4, "hello.sh", 12, NAVY, True, mono=True)
    notes = [(5.2, "어떤 프로그램으로 실행할지 (셔뱅)", GREEN), (4.58, "변수 만들기: = 양쪽에 빈칸 없이", BLUE),
             (3.96, "변수 쓰기: $이름", ORANGE)]
    for y, s, c in notes:
        arrow(ax, 10.3, y, 12.0, y, c, lw=1.4)
        text(ax, 12.2, y, s, 11, c, True, ha="left")
    box(ax, 0.6, 0.5, 24.8, 1.8, "chmod +x hello.sh   →   ./hello.sh   →   안녕, hong", "navy", 13, True, mono=True)
    save(fig, "fig_script")


# ============================================================ 터미널 화면 (ANSI → PNG)
PALETTE = ["#0c0c0c", "#c50f1f", "#13a10e", "#c19c00", "#0037da", "#881798", "#3a96dd", "#cccccc",
           "#767676", "#e74856", "#16c60c", "#f9f1a5", "#3b78ff", "#b4009e", "#61d6d6", "#f2f2f2"]
BG, FG = "#0c0c0c", "#cccccc"


def parse_ansi(line):
    """한 줄을 [(글자, 앞색, 뒷색, 굵게)] 로 바꾼다."""
    out = []
    fg, bg, bold, rev = None, None, False, False
    for part in re.split(r"(\x1b\[[0-9;]*m)", line):
        m = re.fullmatch(r"\x1b\[([0-9;]*)m", part)
        if m:
            codes = [int(c) if c else 0 for c in m.group(1).split(";")]
            i = 0
            while i < len(codes):
                c = codes[i]
                if c == 0:
                    fg, bg, bold, rev = None, None, False, False
                elif c == 1:
                    bold = True
                elif c == 7:
                    rev = True
                elif c == 22:
                    bold = False
                elif c == 27:
                    rev = False
                elif 30 <= c <= 37:
                    fg = PALETTE[c - 30]
                elif 90 <= c <= 97:
                    fg = PALETTE[c - 90 + 8]
                elif c == 39:
                    fg = None
                elif 40 <= c <= 47:
                    bg = PALETTE[c - 40]
                elif 100 <= c <= 107:
                    bg = PALETTE[c - 100 + 8]
                elif c == 49:
                    bg = None
                elif c in (38, 48) and i + 2 < len(codes) and codes[i + 1] == 5:
                    n = codes[i + 2]
                    col = PALETTE[n] if n < 16 else "#cccccc"
                    if c == 38:
                        fg = col
                    else:
                        bg = col
                    i += 2
                i += 1
            continue
        for ch in part:
            f, b = fg or FG, bg or BG
            if rev:
                f, b = b, f
            out.append((ch, f, b, bold))
    return out


def term_png(name, title="hong@mypc: ~/linux-lab", crop_rows=None):
    src = SCREENS / f"{name}.ans"
    if not src.exists():
        print("  (화면 없음, 건너뜀):", name)
        return
    import unicodedata
    lines = src.read_text(encoding="utf-8").rstrip("\n").split("\n")
    if crop_rows:
        lines = lines[:crop_rows]
    size = 30
    font = ImageFont.truetype(D2 or "C:/Windows/Fonts/consola.ttf", size)
    hfont = ImageFont.truetype("C:/Windows/Fonts/malgun.ttf", int(size * 0.9))
    cw = round(font.getlength("M"))
    ch = int(size * 1.45)
    cols = max(len(l) for l in [re.sub(r"\x1b\[[0-9;]*m", "", x) for x in lines]) + 2
    cols = max(cols, 40)
    pad, bar = 24, 64
    W, H = cols * cw + pad * 2, len(lines) * ch + pad * 2 + bar
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, bar], fill="#2b2b2b")
    for i, c in enumerate(["#ff5f57", "#febc2e", "#28c840"]):
        pass
    d.text((pad, bar / 2), title, fill="#d0d0d0", font=hfont, anchor="lm")
    for k, x in enumerate([W - 150, W - 95, W - 40]):
        d.text((x, bar / 2), ["─", "□", "✕"][k], fill="#bbbbbb", font=hfont, anchor="mm")
    for r, line in enumerate(lines):
        x = pad
        y = bar + pad + r * ch
        for (c, f, b, bold) in parse_ansi(line.replace("\r", "")):
            wide = unicodedata.east_asian_width(c) in "WF"
            w = cw * (2 if wide else 1)
            if b != BG:
                d.rectangle([x, y, x + w, y + ch], fill=b)
            if c.strip():
                fnt = font if (D2 or not wide) else hfont
                d.text((x, y + ch / 2), c, fill=f, font=fnt, anchor="lm")
                if bold:
                    d.text((x + 1, y + ch / 2), c, fill=f, font=fnt, anchor="lm")
            x += w
    img.save(OUT / f"{name}.png")
    print("화면:", name)


def main():
    for f in [fig_overview, fig_shell, fig_prompt, fig_command, fig_tree, fig_ls_l, fig_path, fig_vim_modes,
              fig_pipe, fig_redirect, fig_permission, fig_chmod_num, fig_apt, fig_path_env, fig_port,
              fig_ssh_key, fig_script]:
        f()
    titles = {"term_man": "hong@mypc: ~", "term_top": "hong@mypc: ~"}
    for p in sorted(SCREENS.glob("*.ans")):
        term_png(p.stem, titles.get(p.stem, "hong@mypc: ~/linux-lab"))


if __name__ == "__main__":
    main()
