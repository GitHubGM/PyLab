FROM python:3.12-slim AS application
WORKDIR /srv
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY backend backend
COPY course course
COPY tests tests
COPY scripts scripts
COPY alembic.ini compose.yaml ./
ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1
USER 65534:65534

FROM application AS validation
COPY sandbox/suite.py sandbox/suite.py
USER root
COPY course-requirements.txt .
RUN pip install --no-cache-dir -r course-requirements.txt
ENV MPLCONFIGDIR=/tmp/mpl MPLBACKEND=Agg
USER 65534:65534
CMD ["python","scripts/validate_course.py"]
