from memory_bank import MemoryBank


def test_memory_add_search():
    mb = MemoryBank(db_path=':memory:')
    mb.add_memory('u1', 'User prefers Hindi')
    res = mb.search('u1', 'Hindi')
    assert len(res) >= 1

