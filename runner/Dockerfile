FROM docker:27-cli AS cli
FROM python:3.12-slim
COPY --from=cli /usr/local/bin/docker /usr/local/bin/docker
WORKDIR /srv
COPY . .
CMD ["python","service.py"]
