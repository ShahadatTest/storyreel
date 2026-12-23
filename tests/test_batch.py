import pytest

from storyreel.cli import main


@pytest.fixture
def rendered(monkeypatch):
    paths = []

    def capture(audio, ass, path, duration, background, options):
        paths.append(path.name)

    monkeypatch.setattr("storyreel.pipeline.render", capture)
    return paths


def _run(tmp_path, *inputs):
    return main(["make", *map(str, inputs), "--tts", "silent", "--size", "270x480", "--out", str(tmp_path / "out")])


def test_folder_renders_every_story_and_reports_the_broken_one(tmp_path, rendered, capsys):
    stories = tmp_path / "stories"
    stories.mkdir()
    (stories / "a.txt").write_text("First title\n\nSome words.", encoding="utf-8")
    (stories / "b.txt").write_text("Only a title", encoding="utf-8")
    (stories / "c.md").write_text("# Third title\n\nMore words.", encoding="utf-8")
    (stories / "notes.csv").write_text("ignored", encoding="utf-8")

    assert _run(tmp_path, stories) == 1
    assert rendered == ["first-title.mp4", "third-title.mp4"]
    assert "1 of 3 stories failed" in capsys.readouterr().err


def test_same_title_does_not_overwrite_the_earlier_videos(tmp_path, rendered, capsys):
    for name in ("a.txt", "b.txt"):
        (tmp_path / name).write_text("Same title\n\nSome words.", encoding="utf-8")

    assert _run(tmp_path, tmp_path / "a.txt", tmp_path / "b.txt") == 1
    assert rendered == ["same-title.mp4"]
    assert "would be overwritten" in capsys.readouterr().err


def test_empty_folder_is_an_error(tmp_path, rendered):
    with pytest.raises(SystemExit, match="no story files"):
        _run(tmp_path, tmp_path)
