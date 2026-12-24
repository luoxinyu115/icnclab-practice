"""text_tools 的測試。"""

import pytest

from practice.text_tools import shorten


def test_short_text_is_unchanged() -> None:
    """剛好等於上限時不截短。"""
    assert shorten("實驗室", 3) == "實驗室"


def test_long_text_is_cut_to_the_limit() -> None:
    """超過上限時截短，而且連同刪節號不超過上限。"""
    assert shorten("實驗室新手村", 4) == "實驗室…"


def test_limit_below_one_is_rejected() -> None:
    """不合理的上限要被擋下。"""
    with pytest.raises(ValueError):
        shorten("實驗室", 0)
