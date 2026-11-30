from http import HTTPStatus

import pytest

from posts.models import Comment


@pytest.mark.django_db
@pytest.mark.parametrize('method', ('get', 'patch', 'delete'))
def test_comment_cannot_be_accessed_under_another_post(
    user_client, another_post, comment_1_post, method
):
    response = getattr(user_client, method)(
        f'/api/v1/posts/{another_post.id}/comments/{comment_1_post.id}/',
        data={'text': 'Changed'},
    )
    assert response.status_code == HTTPStatus.NOT_FOUND
    comment_1_post.refresh_from_db()
    assert comment_1_post.text == 'Коммент 1'


@pytest.mark.django_db
def test_comment_author_and_parent_come_from_request(
    user_client, user, another_user, post, another_post
):
    response = user_client.post(
        f'/api/v1/posts/{post.id}/comments/',
        data={
            'text': 'Comment',
            'author': another_user.id,
            'post': another_post.id,
        },
    )
    assert response.status_code == HTTPStatus.CREATED
    comment = Comment.objects.get(pk=response.data['id'])
    assert comment.author == user
    assert comment.post == post


@pytest.mark.django_db
def test_comment_update_cannot_change_author_or_parent(
    user_client, user, another_user, post, another_post, comment_1_post
):
    response = user_client.patch(
        f'/api/v1/posts/{post.id}/comments/{comment_1_post.id}/',
        data={
            'text': 'Updated',
            'author': another_user.id,
            'post': another_post.id,
        },
    )
    assert response.status_code == HTTPStatus.OK
    comment_1_post.refresh_from_db()
    assert comment_1_post.text == 'Updated'
    assert comment_1_post.author == user
    assert comment_1_post.post == post
