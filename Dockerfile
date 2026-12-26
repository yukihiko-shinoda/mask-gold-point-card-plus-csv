FROM python:3.13.3-slim-bookworm
RUN pip install --no-cache-dir uv==0.7.9
WORKDIR /workspace
COPY pyproject.toml uv.lock /workspace/
# Install dependencies only, since the project itself can't be built before its source is copied.
RUN uv sync --no-install-project
COPY . /workspace/
RUN uv sync
ENTRYPOINT [ "uv", "run", "mask-gold-point-card-plus-csv" ]
