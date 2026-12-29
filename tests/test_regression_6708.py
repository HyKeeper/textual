from textual.geometry import Offset
from textual.selection import Selection


def test_extract_out_of_range_start_line_returns_empty() -> None:
    """An out-of-range start line equal to end_line must not raise IndexError."""
    selection = Selection(Offset(0, 1), Offset(0, 1))
    assert selection.extract("hello\n") == ""
