# Configuration

Settings come from environment variables.

| Variable | Default | Purpose |
| --- | --- | --- |
| `DJANGO_SECRET_KEY` | insecure dev key | Set a real one in production |
| `DJANGO_DEBUG` | `True` | `0` or `false` in production |
| `DJANGO_ALLOWED_HOSTS` | empty | Comma-separated, required when debug is off |
| `DJANGO_STATIC_ROOT` | `static` | Where `collectstatic` writes, relative to the working directory |
| `DJANGO_MEDIA_ROOT` | `media` | Uploaded images, relative to the working directory |
| `POSTGRES_DB` | `newslytics` | Database name |
| `POSTGRES_USER` | `newslytics` | Database user |
| `POSTGRES_PASSWORD` | `newslytics` | Database password |
| `POSTGRES_HOST` | `localhost` | Database host |
| `POSTGRES_PORT` | driver default | Database port |

The Docker image sets `DJANGO_DEBUG=0`, `DJANGO_STATIC_ROOT=/app/static` and
`DJANGO_MEDIA_ROOT=/data/media`.
