from write_data import write_file


def test_write_file(tmp_path):
    write_file(tmp_path / 'foo.txt')

    with open(tmp_path / 'foo.txt') as f:
        data = f.read()

    assert data == 'foobar data'
