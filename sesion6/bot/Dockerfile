FROM python:3.11-slim

WORKDIR /app

RUN pip install --no-cache-dir wheel slixmpp==1.8.6

COPY bot.py /app/bot.py

ENV PYTHONUNBUFFERED=1
ENV BOT_JID=bot@ingserv00
ENV XMPP_HOST=prosody
ENV XMPP_PORT=5222

CMD ["python3", "/app/bot.py"]
