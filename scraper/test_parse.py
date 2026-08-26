from scrapper import parse_listing

def test_parse_listing():
    html = """
    <div class="article">
        <a href="/news/1"><div class="title">Weekly News #1</div></a>
        <div class="excerpt">Summary text</div>
    </div>
    """

    items = parse_listing(html)
    assert len(items) == 1
    assert items[0]["title"] == "Weekly News #1"
    assert items[0]["link"] == "/news/1"
