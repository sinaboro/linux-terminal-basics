#!/bin/bash
# log_report.sh - 4장의 명령들로 접속 기록(access.log) 보고서를 만든다
# 실행: ./log_report.sh [로그파일]     (결과는 화면과 report_날짜.txt 에 함께 남는다)

log=${1:-$HOME/linux-lab/logs/access.log}
out="report_$(date +%Y%m%d).txt"

if [ ! -f "$log" ]; then
    echo "로그 파일이 없습니다: $log" >&2
    exit 1
fi

{                                    # { } 안의 모든 출력을 한꺼번에 tee 로 보낸다
    echo "===== 접속 기록 보고서 ($(date '+%Y-%m-%d %H:%M')) ====="
    echo "대상 파일 : $log"
    echo "전체 요청 : $(wc -l < "$log") 건"
    echo "서버 오류 : $(grep -c '" 500 ' "$log") 건 (상태 코드 500)"
    echo
    echo "[ 많이 접속한 IP 3곳 ]"
    cut -d" " -f1 "$log" | sort | uniq -c | sort -rn | head -n 3
    echo
    echo "[ 상태 코드별 요청 수 ]"
    cut -d" " -f9 "$log" | sort | uniq -c | sort -rn
} | tee "$out"                       # tee: 화면에도 보여 주고 파일에도 쓴다

echo
echo "보고서 저장: $out"
