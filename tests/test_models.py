import pytest

import bigram
import trigram

COFFEE = "القهوة مرة القهوة طيبة القهوة مرة"


def test_bigram_probs_match_the_counts():
    p = bigram.probs(bigram.train(COFFEE), "القهوة")
    assert p["مرة"] == pytest.approx(2 / 3)
    assert p["طيبة"] == pytest.approx(1 / 3)


def test_low_temperature_favours_the_likely_word():
    p = bigram.probs(bigram.train(COFFEE), "القهوة", temperature=0.5)
    assert p["مرة"] == pytest.approx(0.8)


def test_bigram_stops_at_an_unknown_word():
    assert bigram.generate(bigram.train(COFFEE), "شاي") == "شاي"


def test_trigram_uses_two_words():
    counts = trigram.train(COFFEE)
    assert trigram.probs(counts, ("مرة", "القهوة")) == {"طيبة": 1.0}
