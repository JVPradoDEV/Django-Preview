import pytest

from blog.factories import PostFactory

@pytest.fixture

def post_published(db):
    return PostFactory(title='pytest with factory')


def test_create_published_post(post_published):
    assert post_published.title == 'pytest with factory'