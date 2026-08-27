from http import HTTPStatus


def test_root(client):
    response = client.get('/')

    assert response.status_code == HTTPStatus.OK
    assert response.json() == {'message': 'Olá python'}


def test_create_user(client):
    # act
    response = client.post(
        '/users/',
        json={
            'username': 'Usuário de Teste',
            'email': 'alice@example.com',
            'password': 'secret',
        },
    )

    # assert
    assert response.status_code == HTTPStatus.CREATED
    assert response.json() == {
        'username': 'Usuário de Teste',
        'email': 'alice@example.com',
        'id': 1,
    }


def test_update_user(client):
    response = client.put(
        'users/1',
        json={
            'username': 'bob',
            'email': 'bob@example.com',
            'password': 'mynewpassword',
        },
    )
    assert response.status_code == HTTPStatus.OK
    assert response.json() == {
        'username': 'bob',
        'email': 'bob@example.com',
        'id': 1,
    }


def test_update_user_not_fount(client):
    response = client.put(
        'users/3',
        json={
            'username': 'bob',
            'email': 'bob@example.com',
            'password': 'mynewpassword',
        },
    )
    assert response.status_code == HTTPStatus.NOT_FOUND
    assert response.json() == {'detail': 'User not found'}


# def test_user_delete(client):
#     response = client.delete('/users/1')
#
#     assert response.status_code == HTTPStatus.OK
#     assert response.json() == {'message': 'User deleted'}
#
#
# def test_user_delete_not_found(client):
#     response = client.delete('/users/1')
#
#     assert response.status_code == HTTPStatus.NOT_FOUND
#     assert response.json() == {'detail': 'User not found'}
#


def test_user_get_by_id(client):
    response = client.get('/users/1')

    assert response.status_code == HTTPStatus.OK
    assert response.json() == {
        'username': 'bob',
        'email': 'bob@example.com',
        'id': 1,
    }
