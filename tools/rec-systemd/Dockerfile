# 교안 결과 기록용: systemd 가 도는 실습 컨테이너 (6장 서비스, 8장 ssh 서버)
# WSL·EC2 의 우분투처럼 PID 1 이 systemd 다.
#   policy-rc.d 를 지운다: 설치한 서비스(nginx, ssh)가 바로 켜지게
#   60-unminimize 를 지운다: 도커용 최소 이미지 안내 문구(WSL·EC2 에는 없다)가 ssh 접속 화면에 나오지 않게
FROM linux-lab-rec
USER root
RUN apt-get update && DEBIAN_FRONTEND=noninteractive apt-get install -y systemd systemd-sysv dbus \
    && rm -rf /var/lib/apt/lists/* \
    && rm -f /usr/sbin/policy-rc.d /etc/update-motd.d/60-unminimize
STOPSIGNAL SIGRTMIN+3
CMD ["/sbin/init"]
