from gemini_data_extractor import main


def test_run_output_stdout(monkeypatch, capsys, tmp_path):
    class DummyCaller:
        def __init__(self, api_key):
            pass

        def extract(self, path, prompt_path=None, prompt=None, verbose=False):
            return "extracted content"

    monkeypatch.setattr("gemini_data_extractor.main.ApiCaller", DummyCaller)

    # call run with output_stdout True
    main.run(
        api_key="k",
        file_path=str(tmp_path / "f.txt"),
        prompt_path="p",
        prompt=None,
        output_path=None,
        output_stdout=True,
        verbose=False,
    )

    captured = capsys.readouterr()
    assert "extracted content" in captured.out
