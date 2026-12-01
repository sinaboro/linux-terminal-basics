#!/bin/bash
# backup.sh - 디렉터리를 날짜가 붙은 압축 파일로 백업하고, 오래된 백업은 지운다
# 실행: ./backup.sh 백업할디렉터리
#   예) ./backup.sh ~/linux-lab/docs   →   ~/backups/docs_20261201_103000.tar.gz

src=${1:-$HOME/linux-lab}            # 인자가 없으면 기본값 ~/linux-lab  ( ${변수:-기본값} )
dest=$HOME/backups                   # 백업을 모아 둘 곳
keep=3                               # 최근 몇 개까지 남길지

if [ ! -d "$src" ]; then             # ! = 반대. 디렉터리가 "아니면"
    echo "오류: $src 디렉터리가 없습니다." >&2   # >&2 = 오류 메시지는 표준 오류로
    exit 1
fi

mkdir -p "$dest"
name=$(basename "$src")              # 경로의 마지막 이름만 (예: docs)
stamp=$(date +%Y%m%d_%H%M%S)         # 20261201_103000 모양
file="$dest/${name}_${stamp}.tar.gz"

# tar: -c 묶기, -z gzip 압축, -f 파일 이름 / -C 위치로 가서 그 안의 name 을 묶는다
tar -czf "$file" -C "$(dirname "$src")" "$name"
echo "백업 완료: $file ($(du -h "$file" | cut -f1))"

# 같은 이름의 백업을 새것부터 나열해서, keep 개를 넘는 오래된 것은 지운다
ls -1t "$dest/${name}"_*.tar.gz | tail -n +$((keep + 1)) | while read -r old; do
    rm -f "$old"
    echo "오래된 백업 삭제: $old"
done
