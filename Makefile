.PHONY: dev stop migrate rollback logs lint format shell

dev:
	docker compose up

stop:
	docker compose down

migrate:
	docker compose exec api alembic upgrade head

rollback:
	docker compose exec api alembic downgrade -1

logs:
	docker compose logs -f api

shell:
	docker compose exec api python

lint:
	docker compose exec api ruff check .

format:
	docker compose exec api black .