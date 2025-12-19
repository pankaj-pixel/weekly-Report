###############################################################################
# base image
###############################################################################
FROM python:3.8-slim as base

MAINTAINER Neil Ward "user@email.com"

###############################################################################
# build environment
###############################################################################
FROM base as builder

# Install system dependencies for building packages
RUN apt-get update && apt-get install -y \
    build-essential \
    libffi-dev \
    libssl-dev \
    libxml2-dev \
    libxslt1-dev \
    zlib1g-dev \
    gcc \
    python3-dev \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /install

# Copy requirements first
COPY requirements.txt /install/
# Copy common library (if your requirements depend on it)
COPY common /install/common

# Upgrade pip and install Python packages into /install
RUN pip install --upgrade pip
RUN pip install --target /install -r requirements.txt

###############################################################################
# production environment
###############################################################################
FROM base as production

COPY --from=builder /install /usr/local
COPY app /app/

ENV PATH="/usr/local:/usr/lib:$PATH"
ENV PYTHONPATH="/usr/local"

WORKDIR /app

RUN groupadd -r report -g 433 && \
    useradd -u 431 -r -g report -d /report -s /sbin/nologin -c "Docker image user" report && \
    chown -R report:report /app && \
    echo "root:youshouldntknowthis" | chpasswd

USER report

CMD ["python","app.py"]
