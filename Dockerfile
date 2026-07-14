FROM swr.cn-north-4.myhuaweicloud.com/ddn-k8s/docker.io/python:3.13.13-slim

WORKDIR /app

RUN apt-get update && apt-get install -y \
    wget \
    unzip \
    chromium \
    chromium-driver \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple

COPY . .

RUN mkdir -p reports screenshots logs

ENV CHROMEDRIVER_PATH=/usr/lib/chromium-driver/chromedriver
ENV CHROME_PATH=/usr/bin/chromium

CMD ["python", "-m", "pytest", "-v", "--html=reports/report.html", "--self-contained-html"]