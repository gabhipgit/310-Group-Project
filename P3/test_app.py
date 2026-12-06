# AI-ASSISTED: Used AI assistance for rare-word 404 handling, and PoetryDB non-200 error handling.
from unittest.mock import patch
from app import app
from poetry import fetch_poems_for_words


def _make_tracks(count=10):
    return {
        "recenttracks": {
            "track": [
                {"name": f"Track {i}", "artist": {"#text": f"Artist {i}"}}
                for i in range(count)
            ]
        }
    }


def test_confirm_vibes_returns_up_to_five_poems():
    """Check 1 (success): confirming vibe words fetches and displays matched poems."""
    sample_tracks_resp = _make_tracks(10)
    mock_poems = [
        {
            "title": f"Poem {i}",
            "author": "Poet",
            "lines": [f"Line {i}A", f"Line {i}B"],
        }
        for i in range(1, 8)
    ]

    class FakeResp:
        status_code = 200

        @staticmethod
        def json():
            return mock_poems

    client = app.test_client()
    with patch("app.get_recent_tracks", return_value=(200, sample_tracks_resp)), \
         patch("app.add_to_vibes"), \
         patch("poetry.requests.get", return_value=FakeResp()):
        resp = client.post(
            "/data",
            data={
                "username": "testuser",
                "action": "confirm",
                "confirmed_words": '["rain", "midnight"]',
                "vibe_summary": "Quiet night mood.",
            },
        )

    assert resp.status_code == 200
    body = resp.get_data(as_text=True)
    assert "Poem 1" in body
    assert "Poem 5" in body
    assert "Poem 6" not in body


def test_no_vibes_triggers_regeneration():
    """Check 2 (regen flow): choosing No regenerates a new set of vibe words."""
    sample_tracks_resp = _make_tracks(10)
    client = app.test_client()
    with patch("app.get_recent_tracks", return_value=(200, sample_tracks_resp)), \
         patch("app.regenerate_vibes", return_value={"vibe": "Fresh vibe", "words": ["ocean", "drift"]}), \
         patch("app.add_to_vibes"):
        resp = client.post(
            "/data",
            data={
                "username": "testuser",
                "action": "regen",
                "prev_words": '["obscureword"]',
            },
        )

    assert resp.status_code == 200
    body = resp.get_data(as_text=True)
    assert "ocean" in body
    assert "drift" in body


def test_rare_words_return_clear_message_no_poems():
    """Check 3 (failure/empty): rare vibe words returning 404 give a clear error message."""
    class Fake404Resp:
        status_code = 404

        @staticmethod
        def json():
            return {"status": 404}

    with patch("poetry.requests.get", return_value=Fake404Resp()):
        result = fetch_poems_for_words(["xyzzyvibe123", "qwertyvibe999"], max_poems=5)

    assert result["poems"] == []
    assert result["error"] is not None
    assert "No poems found" in result["error"]


def test_poetrydb_non_200_status_code_handled():
    """Check 4 (failure/API status): non-200 HTTP status is caught cleanly."""
    class Fake503Resp:
        status_code = 503

        @staticmethod
        def json():
            return {}

    with patch("poetry.requests.get", return_value=Fake503Resp()):
        result = fetch_poems_for_words(["rain"], max_poems=5)

    assert result["poems"] == []
    assert result["error"] is not None
    assert "503" in result["error"]