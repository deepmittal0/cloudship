FROM python:3.12-slim
WORKDIR /app
COPY report.py server.py ./
COPY sql/ sql/
COPY data/observations.csv data/observations.csv
COPY docs/dashboard.html docs/dashboard.html
USER 65534:65534
EXPOSE 8000
HEALTHCHECK --timeout=3s CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/health',timeout=2)"
CMD ["python","server.py","--host","0.0.0.0"]
