"""處理文字的小函式。新增函式時，照 ``shorten`` 的寫法補上 docstring 與測試。"""


def shorten(text: str, max_length: int) -> str:
    """把過長的文字截短，結尾補上刪節號。

    Args:
        text: 原始文字。
        max_length: 結果最多幾個字，刪節號算一個字。

    Returns:
        沒有超過長度時傳回原文，否則傳回截短後的文字。

    Raises:
        ValueError: ``max_length`` 小於 1。
    """
    if max_length < 1:
        raise ValueError("max_length 至少要是 1")
    if len(text) <= max_length:
        return text
    # 刪節號也佔一個字，所以原文只留 max_length - 1 個字，結果才不會超長。
    return text[: max_length - 1] + "…"
