"""Render startup must preserve ordering, privacy and idempotent demo data."""
from types import SimpleNamespace
import importlib
import sys

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient
from sqlalchemy import event, select

from app.db.session import SessionLocal, engine
from app.models.entities import Availability
from app.seed import seed
from app.start_render import main


@pytest.mark.parametrize('flag', [None, 'false', 'true'])
def test_startup_migrates_first_and_only_seeds_on_request(monkeypatch, flag):
    calls = []
    monkeypatch.delenv('VITALSYNC_STARTUP_SEED', raising=False)
    if flag is not None:
        monkeypatch.setenv('VITALSYNC_STARTUP_SEED', flag)
    monkeypatch.setenv('PORT', '12345')
    monkeypatch.setattr('alembic.command.upgrade', lambda cfg, target: calls.append(target))
    monkeypatch.setattr('app.seed.seed', lambda: calls.append('seed'))
    monkeypatch.setitem(sys.modules, 'app.render', SimpleNamespace(app='portal'))
    monkeypatch.setattr('uvicorn.run', lambda app, **kw: calls.append((app, kw['port'], kw['host'])))
    expected = ['head', 'seed'] if flag == 'true' else ['head']
    main()
    assert calls == [*expected, ('portal', 12345, '0.0.0.0')]


def test_failed_migration_does_not_start_service(monkeypatch):
    def fail(*args):
        raise RuntimeError('migration failed')

    monkeypatch.setenv('VITALSYNC_STARTUP_SEED', 'true')
    monkeypatch.setattr('alembic.command.upgrade', fail)
    monkeypatch.setattr('app.seed.seed', lambda: pytest.fail('unexpected seed'))
    monkeypatch.setattr('uvicorn.run', lambda *a, **kw: pytest.fail('unexpected server'))
    with pytest.raises(RuntimeError, match='migration failed'):
        main()


def test_repeat_seed_fetches_one_schedule_per_doctor_and_preserves_edits():
    with SessionLocal.begin() as db:
        first = db.scalar(select(Availability).order_by(Availability.id))
        first.published = False
        slot_id = first.id

    reads = []

    def track(connection, cursor, statement, parameters, context, many):
        if statement.startswith('SELECT') and 'FROM doctor_availability' in statement:
            reads.append(statement)

    event.listen(engine, 'before_cursor_execute', track)
    try:
        seed()
    finally:
        event.remove(engine, 'before_cursor_execute', track)
    assert len(reads) == 5
    with SessionLocal() as db:
        assert db.get(Availability, slot_id).published is False
        slots = db.execute(select(Availability.doctor_id, Availability.starts_at)).all()
        assert len(slots) == len(set(slots)) == 5 * 21 * 6


def test_only_versioned_static_bundles_are_cacheable(tmp_path, monkeypatch):
    import app.main as portal

    web = tmp_path / 'web'
    assets = web / 'assets'
    assets.mkdir(parents=True)
    (web / 'index.html').write_text('demo')
    for name in ('index-abC_01-9.js', 'style-12345678.css', 'unversioned.js'):
        (assets / name).write_text('/* test */')
    monkeypatch.chdir(tmp_path)
    # Mount the real static handler on a separate app, not the shared API fixture.
    site = FastAPI()
    site.middleware('http')(portal.browser_security)
    monkeypatch.setattr(portal, 'app', site)
    monkeypatch.delitem(sys.modules, 'app.render', raising=False)
    try:
        importlib.import_module('app.render')
        with TestClient(site) as client:
            for path in ('/assets/index-abC_01-9.js', '/assets/style-12345678.css'):
                result = client.get(path)
                assert result.status_code == 200
                assert result.headers['cache-control'] == 'public, max-age=31536000, immutable'
            for path, status in (('/login', 200), ('/assets/unversioned.js', 200),
                                 ('/assets/gone-abcdefgh.js', 404), ('/api/missing', 404)):
                result = client.get(path)
                assert result.status_code == status
                assert result.headers['cache-control'] == 'no-store'
    finally:
        sys.modules.pop('app.render', None)
