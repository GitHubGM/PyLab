FROM python:3.12-slim
COPY bootstrap.py /opt/bootstrap.py
COPY suite.py /opt/suite.py
COPY install.py /opt/install.py
ENV HOME=/tmp MPLCONFIGDIR=/tmp/mpl MPLBACKEND=Agg OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
RUN install -d -o 65534 -g 65534 -m 0755 /publish && touch /publish/.pylab-volume
USER 65534:65534
WORKDIR /tmp
