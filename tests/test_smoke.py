import requests

from app import main


def test_imports() -> None:
    assert callable(main.main)
    assert requests.__version__
