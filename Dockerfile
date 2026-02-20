FROM openhab/openhab:4.1.0

RUN apt-get update && apt-get install -y python3 python3-pip

COPY openhab_conf/td_generator.py /openhab/conf/td_generator.py