"""A large resource's SHA-256 persists across processes in a sidecar keyed (path, mtime_ns, size, inode)."""

import hashlib
import os

import pytest

from GSE import lexical_evidence as le


@pytest.fixture
def sidecar(tmp_path, monkeypatch):
    target = tmp_path / "side" / "digests.json"
    monkeypatch.setenv("GSE_DIGEST_SIDECAR", str(target))
    monkeypatch.setattr(le, "SIDECAR_MIN_BYTES", 0)
    le._digest.cache_clear()
    hashed = []
    real = hashlib.file_digest

    def counting(stream, algorithm):
        hashed.append(1)
        return real(stream, algorithm)

    monkeypatch.setattr(le.hashlib, "file_digest", counting)
    yield target, hashed
    le._digest.cache_clear()


def _identity(path):
    le._digest.cache_clear()  # a new process has no in-memory cache
    return le.resource_identity(path)


def test_digest_is_the_same_value_and_read_once_across_processes(tmp_path, sidecar):
    target, hashed = sidecar
    data = tmp_path / "lex.db"
    data.write_bytes(b"lexicon" * 1000)
    first = _identity(data)
    second = _identity(data)
    assert first == second == {"path": str(data.resolve()), "state": "read", "sha256": hashlib.sha256(b"lexicon" * 1000).hexdigest()}
    assert len(hashed) == 1 and target.is_file()


def test_changed_key_rehashes(tmp_path, sidecar):
    _, hashed = sidecar
    data = tmp_path / "lex.db"
    data.write_bytes(b"a" * 100)
    _identity(data)
    data.write_bytes(b"b" * 200)
    assert _identity(data)["sha256"] == hashlib.sha256(b"b" * 200).hexdigest()
    os.utime(data, ns=(1, 1))
    assert _identity(data)["sha256"] == hashlib.sha256(b"b" * 200).hexdigest()
    assert len(hashed) == 3


def test_small_files_are_not_persisted(tmp_path, sidecar, monkeypatch):
    target, hashed = sidecar
    monkeypatch.setattr(le, "SIDECAR_MIN_BYTES", 10**9)
    data = tmp_path / "small.txt"
    data.write_bytes(b"x" * 10)
    _identity(data)
    _identity(data)
    assert len(hashed) == 2 and not target.exists()


@pytest.mark.parametrize("junk", [b"not json", b"[1,2]", b'{"k": 5}'])
def test_malformed_sidecar_is_ignored(tmp_path, sidecar, junk):
    target, hashed = sidecar
    target.parent.mkdir(parents=True)
    target.write_bytes(junk)
    data = tmp_path / "lex.db"
    data.write_bytes(b"z" * 50)
    assert _identity(data)["sha256"] == hashlib.sha256(b"z" * 50).hexdigest()
    assert _identity(data)["sha256"] == hashlib.sha256(b"z" * 50).hexdigest()


def test_unwritable_sidecar_only_means_rehash(tmp_path, monkeypatch, sidecar):
    _, hashed = sidecar
    blocker = tmp_path / "blocked"
    blocker.write_text("a file, not a directory")
    monkeypatch.setenv("GSE_DIGEST_SIDECAR", str(blocker / "digests.json"))
    data = tmp_path / "lex.db"
    data.write_bytes(b"q" * 50)
    assert _identity(data)["sha256"] == hashlib.sha256(b"q" * 50).hexdigest()
    assert _identity(data)["sha256"] == hashlib.sha256(b"q" * 50).hexdigest()
    assert len(hashed) == 2
