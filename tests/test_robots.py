from websec_toolkit.robots import disallowed_paths


def test_disallowed_paths_parses_robots():
    text = "User-agent: *\nDisallow: /admin\nDisallow: /private\nAllow: /\n"
    assert disallowed_paths(text) == ["/admin", "/private"]


def test_disallowed_paths_ignores_empty():
    assert disallowed_paths("Disallow:\n") == []
