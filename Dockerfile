FROM ghcr.io/astral-sh/uv:python3.12-bookworm-slim

WORKDIR /opt

ENV \
    # python
    PYTHONUNBUFFERED=1 \
    # prevents python creating .pyc files
    PYTHONDONTWRITEBYTECODE=1 \
    # uv
    UV_COMPILE_BYTECODE=1 \
    UV_LINK_MODE=copy

COPY ./pyproject.toml ./uv.lock ./

ARG DEV
# Install the project's dependencies using the lockfile and settings
RUN uv sync --frozen --no-install-project $([ "$DEV" = "false" ] && echo "--no-dev" || echo "")

WORKDIR /opt/app
COPY ./happy_api ./happy_api
COPY ./tests ./tests
RUN if [ "$DEV" = "false" ]; then rm -dr ./tests; fi
RUN uv sync --frozen $([ "$DEV" = "false" ] && echo "--no-dev" || echo "")

ENV PATH="/opt/.venv/bin:$PATH"

# Reset the entrypoint, don't invoke `uv`
ENTRYPOINT []
