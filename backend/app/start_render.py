"""Start the single Render worker only after the database is ready."""
import os
from time import perf_counter


def main():
    started = perf_counter()
    from alembic import command
    from alembic.config import Config

    # Reuse the same interpreter, models and SQLAlchemy pool across all stages.
    # A failed migration or requested seed must stop startup before binding PORT.
    command.upgrade(Config('alembic.ini'), 'head')
    migrated = perf_counter()
    seed_enabled = os.getenv('VITALSYNC_STARTUP_SEED', 'false').lower() == 'true'
    if seed_enabled:
        from app.seed import seed
        seed()
    seeded = perf_counter()

    import uvicorn
    from app.render import app

    print(
        f'VITALSYNC startup migrations={migrated - started:.2f}s '
        f'seed={seeded - migrated:.2f}s enabled={seed_enabled} '
        f'app={perf_counter() - seeded:.2f}s',
        flush=True,
    )
    uvicorn.run(app, host='0.0.0.0', port=int(os.getenv('PORT') or 10000),
                workers=1, access_log=False)


if __name__ == '__main__':
    main()
