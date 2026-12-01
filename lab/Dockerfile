# 리눅스 실습용 Ubuntu 컨테이너 (WSL 을 쓸 수 없는 PC 를 위한 대안)
#   docker build -t linux-lab lab
#   docker run -it --name linux-lab -h mypc linux-lab
FROM ubuntu:26.04

# 도커용 우분투는 크기를 줄이려고 설명서(man)를 빼 두었다. 다시 넣도록 설정을 지운다.
RUN rm -f /etc/dpkg/dpkg.cfg.d/excludes

# 최소 이미지에 빠진 도구를 WSL Ubuntu 와 비슷하게 채운다 (tree 는 6장에서 직접 설치)
RUN apt-get update && DEBIAN_FRONTEND=noninteractive apt-get install -y \
        sudo nano vim less curl wget git file man-db manpages bash-completion command-not-found \
        procps iputils-ping iproute2 openssh-client zip unzip ca-certificates locales tzdata whiptail \
    && DEBIAN_FRONTEND=noninteractive apt-get install -y --reinstall $(dpkg -S /usr/bin/ls | cut -d: -f1) \
    && apt-get update \
    && rm -rf /var/lib/apt/lists/*

# WSL Ubuntu 기본값과 같게 (날짜·메시지는 영어, 한글 파일 내용은 그대로 보인다)
ENV LANG=C.UTF-8 TZ=Asia/Seoul

# 일반 사용자 hong (비밀번호 1234, sudo 가능) - root 로 실습하지 않기 위해
RUN useradd -m -s /bin/bash hong && echo 'hong:1234' | chpasswd && usermod -aG sudo hong
USER hong
WORKDIR /home/hong
CMD ["bash", "-l"]
