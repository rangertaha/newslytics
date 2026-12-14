FROM python:3.13-slim AS build
WORKDIR /src
RUN pip install --no-cache-dir uv
COPY pyproject.toml uv.lock README.md LICENSE ./
COPY newslytics ./newslytics
RUN uv export --frozen --no-dev --no-emit-project -o requirements.txt \
    && pip install --no-cache-dir --prefix=/install -r requirements.txt \
    && pip install --no-cache-dir --prefix=/install --no-deps .

FROM python:3.13-slim
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    DJANGO_DEBUG=0 \
    DJANGO_STATIC_ROOT=/app/static \
    DJANGO_MEDIA_ROOT=/data/media
COPY --from=build /install /usr/local
RUN python -m nltk.downloader -q -d /usr/local/share/nltk_data punkt punkt_tab \
    && DJANGO_SECRET_KEY=collectstatic newslytics collectstatic --noinput -v 0 \
    && useradd --system --uid 10001 --home-dir /data --create-home newslytics
USER newslytics
WORKDIR /data
EXPOSE 8000
VOLUME ["/data"]
CMD ["gunicorn", "newslytics.wsgi:application", "--bind", "0.0.0.0:8000", "--workers", "3"]
