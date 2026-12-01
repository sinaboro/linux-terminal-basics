#!/bin/bash
# check_file.sh - if 로 조건에 따라 다르게 동작하기
# 실행: ./check_file.sh 파일이름

if [ $# -eq 0 ]; then                # 인자가 0개이면 (-eq: 같다)
    echo "사용법: $0 파일이름"         # $0 = 스크립트 자기 이름
    exit 1                           # 1 = 실패로 끝낸다 (0 이 성공)
fi

target=$1

if [ -f "$target" ]; then            # -f: 파일이 있으면
    lines=$(wc -l < "$target")       # < 로 파일을 입력으로 주면 숫자만 나온다
    echo "$target 은(는) 파일입니다. ($lines 줄)"
elif [ -d "$target" ]; then          # -d: 디렉터리이면
    echo "$target 은(는) 디렉터리입니다."
else
    echo "$target 이(가) 없습니다."
    exit 2
fi
