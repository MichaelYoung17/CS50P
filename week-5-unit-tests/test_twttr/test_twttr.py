from twttr import shorten

def test_shorten():
    assert shorten("twitter") == "twttr"
    assert shorten("TWITTER") == "TWTTR"
    assert shorten("7W1773R") == "7W1773R"
    assert shorten("¿¡tWiTtEr!?") == "¿¡tWTtr!?"
