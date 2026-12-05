from converter import _looks_tabular, _render_table


def test_render_table_escapes_pipes_and_pads_empty_cells():
    rows = [["Name", "Value"], ["A|B", "1"], ["C", ""]]

    assert _render_table(rows) == (
        "| Name | Value |\n"
        "|---|---|\n"
        "| A\\|B | 1 |\n"
        "| C |   |"
    )


def test_looks_tabular_accepts_rows_with_multiple_columns():
    rows = [
        ["Name", "Status"],
        ["Report", "Ready"],
        ["Summary", "Pending"],
    ]

    assert _looks_tabular(rows)


def test_looks_tabular_rejects_list_like_rows():
    rows = [
        ["1.", "First"],
        ["2.", "Second"],
        ["3.", "Third"],
    ]

    assert not _looks_tabular(rows)
