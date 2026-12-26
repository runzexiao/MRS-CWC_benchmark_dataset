# Recompute Tables II and III of the MRS-CWC paper from the released data.
# No simulator is needed or installed. The recordings (1.7 GB) are mounted, not copied.
#
#   docker build -t mrs-cwc-eval docker
#   docker run --rm -v "$PWD":/data:ro mrs-cwc-eval
#
# To keep the output files:
#   mkdir -p out && chmod 777 out
#   docker run --rm -v "$PWD":/data:ro -v "$PWD/out":/out -e OUT_DIR=/out mrs-cwc-eval
FROM python:3.11-slim
RUN pip install --no-cache-dir numpy==1.26.4 pandas==2.2.3
WORKDIR /app
COPY *.py /app/
RUN useradd --create-home demo
USER demo
ENV PYTHONUNBUFFERED=1
CMD ["python", "/app/demo.py"]
