#!/bin/bash
# greet.sh - 변수, 인자($1), 입력(read)을 써 보는 첫 스크립트
# 실행: ./greet.sh 홍길동

name=$1                      # $1 = 스크립트 뒤에 쓴 첫째 인자
today=$(date +%Y-%m-%d)      # $( ) = 명령의 결과를 변수에 담는다

echo "안녕하세요, ${name}님!"
echo "오늘은 $today 입니다."
echo "받은 인자 개수: $#"     # $# = 인자의 개수

read -p "좋아하는 과일은? " fruit   # 키보드로 한 줄 입력받아 fruit 에 넣는다 (-p 는 안내 글)
echo "${name}님은 $fruit 를 좋아하는군요."
