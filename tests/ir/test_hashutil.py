import pytest

from frpc.ir.hashutil import (
    choose_enum_tags,
    format_enum_tag,
    fnv1a64,
    hash_name,
    hash_rpc_identity,
)


def test_fnv_stable_for_str_and_bytes():
    assert fnv1a64("ping") == fnv1a64(b"ping")


def test_hash_rpc_identity_matches_fqn_hash():
    assert hash_rpc_identity("auth.login") == fnv1a64("auth.login")


def test_hash_name_lowercases():
    assert hash_name("Ping") == hash_name("ping")


def test_choose_enum_tags_picks_smallest_unique_width():
    width, tags = choose_enum_tags(["ok", "err", "pending"])
    assert width in (8, 16, 32)
    assert len(tags) == 3
    assert len(set(tags)) == 3
    assert all(tag < (1 << width) for tag in tags)


def test_format_enum_tag_width():
    assert format_enum_tag(0xAB, 8) == "0xab"
    assert format_enum_tag(0xABCD, 16) == "0xabcd"
    assert format_enum_tag(0xABCD1234, 32) == "0xabcd1234"
    assert "ull" not in format_enum_tag(0xABCD1234, 32).lower()


def test_choose_enum_tags_reports_hash_collision(monkeypatch):
    import frpc.ir.hashutil as hashutil

    digests = {"a": 0x11111111AAAAAAAA, "b": 0x22222222AAAAAAAA}
    monkeypatch.setattr(hashutil, "hash_name", lambda name: digests[name])
    with pytest.raises(ValueError, match="hash collision") as exc:
        choose_enum_tags(["a", "b"])
    assert "a" in str(exc.value) and "b" in str(exc.value)
