from deepdiff.serialization import load_path_content


def test_load_tsv_uses_tab_delimiter(tmp_path):
    p = tmp_path / 't.tsv'
    p.write_text('a\tb\n1\tx\n')
    assert load_path_content(str(p)) == [{'a': 1, 'b': 'x'}]
