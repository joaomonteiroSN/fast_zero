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
