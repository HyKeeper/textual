"""Regression test for Markdown table column justification (issue 6239)."""

import textual.widgets._markdown as MD
from textual.app import App, ComposeResult
from textual.widgets import Markdown

TABLE_MARKDOWN = """\
| L | C | R | D |
| :--- | :---: | ---: | --- |
| wideleft | widecenter | wideright | widedefault |
| a | b | c | d |\
"""


class MarkdownTableApp(App[None]):
    def compose(self) -> ComposeResult:
        yield Markdown(TABLE_MARKDOWN, open_links=False)


async def test_markdown_table_justification_from_separator_markers() -> None:
    """Alignment markers in the separator justify headers and cell contents."""
    async with MarkdownTableApp().run_test() as pilot:
        await pilot.pause()
        table_content = pilot.app.query_one(MD.MarkdownTableContent)
        cells = list(table_content.query(MD.MarkdownTableCellContents))
        assert len(cells) == 12

        expected = [
            ("L", "left"),
            ("C", "center"),
            ("R", "right"),
            ("D", "left"),
            ("wideleft", None),
            ("widecenter", None),
            ("wideright", None),
            ("widedefault", None),
            ("a", "left"),
            ("b", "center"),
            ("c", "right"),
            ("d", "left"),
        ]
        for cell, (text, alignment) in zip(cells, expected):
            line = cell.render_line(0).text
            assert line.strip() == text
            if alignment is None:
                continue
            start = line.index(text)
            end = start + len(text)
            width = cell.size.width
            if alignment == "left":
                assert start == 0, (text, line, width)
            elif alignment == "right":
                assert end == width, (text, line, width)
            else:
                trailing = width - end
                assert start > 0 and trailing > 0, (text, line, width)
                assert abs(start - trailing) <= 1, (text, line, width)
