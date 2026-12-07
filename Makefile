.PHONY: setup init dev dev-gcs cli cli-docker lint typecheck test check build docker-build ssr-docker-build ssr-docker-run release-ssr demo-setup demo-data demo-dev demo-build demo-preview demo-test

ARGS ?=
MEDIA_DIR ?= ./data/media
CLIENT ?= default
SSR_PORT ?= 3000
CONFIG_FILE ?= photosphere.config.json

setup:
	cd cli && uv sync --dev
	cd ssr && pnpm install --frozen-lockfile

init:
	uv run --project cli photosphere init $(ARGS)

dev:
	cd ssr && pnpm dev

# Automated test GCS emulator only (runtime dev/prod targets a real GCP project)
dev-gcs:
	docker compose up -d fake-gcs-server

cli:
	cd cli && uv run photosphere $(ARGS)

cli-docker:
	mkdir -p $(MEDIA_DIR) skipped .photosphere-cache
	HOST_UID=$$(id -u) HOST_GID=$$(id -g) MEDIA_DIR=$(MEDIA_DIR) docker compose --profile cli run --rm cli $(ARGS)

lint:
	cd cli && uv run ruff check . && uv run ruff format --check .
	cd ssr && pnpm format

typecheck:
	cd cli && uv run pyright src tests && uv run mypy src tests
	cd ssr && pnpm type-check

test:
	cd cli && uv run pytest tests
	cd ssr && pnpm test

check: lint typecheck test

build:
	cd ssr && pnpm build

docker-build:
	docker build -f cli/Dockerfile -t photosphere-cli:local .
	docker build -f ssr/Dockerfile -t photosphere-ssr:local .

ssr-docker-build:
	docker build -f ssr/Dockerfile --target static \
		--build-arg PHOTOSPHERE_CONFIG_FILE=$(patsubst $(CURDIR)/%,%,$(CONFIG_FILE)) \
		-t photosphere-ssr:$(CLIENT) .

ssr-docker-run: ssr-docker-build
	docker rm -f photosphere-ssr-$(CLIENT) 2>/dev/null || true
	docker run -d \
		--name photosphere-ssr-$(CLIENT) \
		--restart unless-stopped \
		-p $(SSR_PORT):3000 \
		-v photosphere_cache_$(CLIENT):/app/.photosphere-cache \
		photosphere-ssr:$(CLIENT)

release-ssr:
	@.scripts/release-ssr.sh \
		$(if $(TAG),--tag $(TAG)) \
		$(if $(BUMP),--bump $(BUMP)) \
		$(if $(filter 1 true yes,$(DRY_RUN)),--dry-run)

demo-setup:
	cd demo && pnpm install

demo-data:
	cd demo && pnpm prepare:data

demo-dev:
	cd demo && pnpm dev

demo-build:
	cd demo && pnpm generate
	rm -rf demo/dist && cp -r demo/.output/public demo/dist

demo-preview:
	cd demo && pnpm preview

demo-test:
	cd demo && pnpm test && pnpm type-check