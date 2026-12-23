from pathlib import Path

import pytest

from storyreel.cli import main


@pytest.mark.parametrize("flag", ["--caption-color", "--highlight"])
@pytest.mark.parametrize("value", ["ABC", "1234567", "red", "##FFFFFF", "FFFFFG"])
def test_cli_rejects_invalid_caption_colors(flag, value, capsys):
    with pytest.raises(SystemExit) as exc:
        main(["make", "unused-story.txt", flag, value])

    assert exc.value.code == 2
    assert f"argument {flag}: expected six hexadecimal digits" in capsys.readouterr().err


def test_cli_accepts_six_digit_caption_colors(tmp_path, monkeypatch):
    path = tmp_path / "story.txt"
    path.write_text("Sample title\n\nThis is a sample story.", encoding="utf-8")
    seen = []
    monkeypatch.setattr("storyreel.cli._render", lambda story, args: seen.append((args.caption_color, args.highlight)))

    assert main(["make", str(path), "--caption-color", "#12aB34", "--highlight", "FEc876"]) == 0
    assert seen == [("#12aB34", "FEc876")]


@pytest.mark.parametrize(("caption_args", "y"), [([], 298), (["--caption-y", "0.5"], 240)])
def test_cli_caption_y_positions_burned_in_captions(tmp_path, monkeypatch, caption_args, y):
    story = tmp_path / "story.txt"
    story.write_text("A small title\n\nSome spoken words.", encoding="utf-8")
    subtitle_scripts = []

    def capture(audio, ass, path, duration, background, options):
        subtitle_scripts.append(ass)

    monkeypatch.setattr("storyreel.pipeline.render", capture)

    assert main(["make", str(story), "--tts", "silent", "--size", "270x480", "--out", str(tmp_path / "out"), *caption_args]) == 0
    (ass,) = subtitle_scripts
    assert any(",Caption," in line and rf"\pos(135,{y})" in line for line in ass.splitlines())
    assert any(",Title," in line and r"\pos(135,202)" in line for line in ass.splitlines())
    assert Path(tmp_path / "out" / "a-small-title.srt").exists()


@pytest.mark.parametrize("value", ["-0.1", "1.1", "nan", "inf", "center"])
def test_cli_rejects_invalid_caption_y(value, capsys):
    with pytest.raises(SystemExit) as exc:
        main(["make", "unused-story.txt", f"--caption-y={value}"])

    assert exc.value.code == 2
    assert "argument --caption-y: expected a fraction between 0 and 1" in capsys.readouterr().err


@pytest.mark.parametrize("subcommand", ["make", "auto", "demo"])
def test_render_commands_document_caption_y(subcommand, capsys):
    with pytest.raises(SystemExit) as exc:
        main([subcommand, "--help"])

    assert exc.value.code == 0
    assert "--caption-y" in capsys.readouterr().out
