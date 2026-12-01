#!/bin/bash
# count_files.sh - for 로 여러 개를 차례로 처리하기
# 실행: ./count_files.sh   (~/linux-lab 안의 디렉터리마다 파일 수를 센다)

cd ~/linux-lab || exit 1             # 이동에 실패하면(|| = 앞이 실패하면) 끝낸다

for dir in */; do                    # */ = 디렉터리들. 하나씩 dir 에 넣어 반복한다
    count=$(find "$dir" -type f | wc -l)
    echo "${dir%/} : 파일 ${count}개"  # ${dir%/} = 끝의 / 를 뗀 이름
done

for i in 1 2 3; do                   # 값을 직접 나열해도 된다
    echo "반복 $i 번째"
done
