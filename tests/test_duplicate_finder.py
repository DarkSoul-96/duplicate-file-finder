import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from duplicate_finder import find_duplicates, human_size, main


def test_finds_identical_content_with_different_names(tmp_path):
    (tmp_path / "a.txt").write_bytes(b"hello world")
    sub = tmp_path / "sub"
    sub.mkdir()
    (sub / "copy.md").write_bytes(b"hello world")
    (tmp_path / "unique.txt").write_bytes(b"different!")

    groups = find_duplicates(tmp_path)
    assert len(groups) == 1
    assert len(groups[0]["files"]) == 2
    assert groups[0]["wasted_bytes"] == len(b"hello world")


def test_same_size_different_content_is_not_duplicate(tmp_path):
    (tmp_path / "a.bin").write_bytes(b"AAAA")
    (tmp_path / "b.bin").write_bytes(b"BBBB")
    assert find_duplicates(tmp_path) == []


def test_min_size_filter(tmp_path):
    (tmp_path / "a.txt").write_bytes(b"xy")
    (tmp_path / "b.txt").write_bytes(b"xy")
    assert find_duplicates(tmp_path, min_size=10) == []
    assert len(find_duplicates(tmp_path, min_size=2)) == 1


def test_empty_folder(tmp_path):
    assert find_duplicates(tmp_path) == []


def test_human_size():
    assert human_size(512) == "512 B"
    assert human_size(2048) == "2.0 KiB"


def test_cli_rejects_missing_folder(capsys):
    assert main(["/definitely/not/a/folder"]) == 2
