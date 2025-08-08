# tests/test_main.py

def test_root(client):
    res = client.get("/")
    assert res.status_code == 200
    assert res.json().get("message") == "Hello World!"

# tests/test_users.py

def test_create_user(client):
    res = client.post(
        "/users/",
        json={
            "username": "testuser",
            "password": "testpass",
            "email": "weeflw@gmail.com"
        }
    )
    assert res.status_code == 200
    data = res.json()
    assert data["username"] == "testuser"
    assert "email" in data


def test_create_user_existing_email(client):
    res = client.post(
        "/users/",
        json={
            "username": "anotheruser",
            "password": "pass",
            "email": "weeflw@gmail.com"  # тот же email
        }
    )
    assert res.status_code == 400
    assert "detail" in res.json()
    assert res.json()["detail"] == "Пользователь с такой почтой уже существует"



# tests/test_auth.py

def test_login_user(client):
    res = client.post(
        "/login",
        data={
            "username": "testuser",
            "password": "testpass"
        }
    )
    assert res.status_code == 200
    json_data = res.json()
    assert "access_token" in json_data
    assert json_data["token_type"] == "bearer"


def test_login_wrong_password(client):
    res = client.post(
        "/login",
        data={
            "username": "testuser",
            "password": "wrongpass"
        }
    )
    assert res.status_code == 403
    assert "detail" in res.json()


def test_create_food(client):
    token = _get_token_or_create_user(client)

    payload = {
        "name": "Test Food",
        "price": 9.99,
        "ingredients": ["ing1", "ing2"]
    }

    res = client.post(
        "/food/",
        json=payload,
        headers={"Authorization": f"Bearer {token}"}
    )

    # В твоём роуте create_food возвращает объект (без явного 201), поэтому ожидаем 200.
    assert res.status_code == 200, f"Unexpected status {res.status_code}: {res.text}"
    data = res.json()
    assert data["name"] == payload["name"]
    assert float(data["price"]) == float(payload["price"])
    assert isinstance(data["ingredients"], list)
    assert "id" in data
    assert "owner_id" in data





def _get_token_or_create_user(client, username="testuser", password="testpass", email="weeflw@gmail.com"):
    # Попробуем залогиниться
    login_res = client.post("/login", data={"username": username, "password": password})
    if login_res.status_code == 200:
        return login_res.json()["access_token"]

    # Если не получилось — создаём пользователя и логинимся снова
    create_res = client.post(
        "/users/",
        json={"username": username, "password": password, "email": email}
    )
    # Разрешаем оба варианта 200/201 (в зависимости от реализации)
    assert create_res.status_code in (200, 201, 400)  # 400 может быть если уже существует — тогда просто логинимся
    login_res = client.post("/login", data={"username": username, "password": password})
    assert login_res.status_code == 200
    return login_res.json()["access_token"]

def test_get_foods(client):
    token = _get_token_or_create_user(client)

    # Запрашиваем список еды
    res = client.get(
        "/food/",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert res.status_code == 200, f"Unexpected status {res.status_code}: {res.text}"
    data = res.json()
    assert isinstance(data, list)
    # Если в базе есть элементы — проверяем структуру первого
    if len(data) > 0:
        first = data[0]
        # ожидаем поля, как в схемах FoodVote / FoodItemResponse
        assert "id" in first
        assert "name" in first
        assert "price" in first
        assert "ingredients" in first
        assert "owner_id" in first
        assert "votes" in first