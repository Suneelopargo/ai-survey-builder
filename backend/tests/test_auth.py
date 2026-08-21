def test_register_and_login_success(client):
    # Register new user
    res = client.post(
        "/api/auth/register",
        json={"email": "newuser@example.com", "password": "password123"},
    )
    assert res.status_code == 200
    data = res.json()
    assert "access_token" in data
    assert data["user"]["email"] == "newuser@example.com"
    assert data["user"]["role"] == "USER"

    # Login with same credentials
    login_res = client.post(
        "/api/auth/login",
        json={"email": "newuser@example.com", "password": "password123"},
    )
    assert login_res.status_code == 200
    assert "access_token" in login_res.json()


def test_register_duplicate_email_fails(client):
    client.post(
        "/api/auth/register",
        json={"email": "dup@example.com", "password": "password123"},
    )
    res = client.post(
        "/api/auth/register",
        json={"email": "dup@example.com", "password": "password123"},
    )
    assert res.status_code == 409
    assert "already registered" in res.json()["detail"]


def test_login_invalid_credentials(client):
    res = client.post(
        "/api/auth/login",
        json={"email": "nonexistent@example.com", "password": "wrongpassword"},
    )
    assert res.status_code == 401
    assert "Invalid email or password" in res.json()["detail"]


def test_me_endpoint_requires_auth(client, regular_user_and_token):
    # Unauthenticated
    unauth_res = client.get("/api/auth/me")
    assert unauth_res.status_code == 401

    # Authenticated
    auth_res = client.get("/api/auth/me", headers=regular_user_and_token["headers"])
    assert auth_res.status_code == 200
    assert auth_res.json()["email"] == regular_user_and_token["email"]


def test_admin_endpoints_require_admin_role(client, regular_user_and_token, admin_user_and_token):
    # Regular user attempting admin endpoint
    res = client.get("/api/auth/users", headers=regular_user_and_token["headers"])
    assert res.status_code == 403

    # Admin user accessing admin endpoint
    res_admin = client.get("/api/auth/users", headers=admin_user_and_token["headers"])
    assert res_admin.status_code == 200
    assert isinstance(res_admin.json(), list)


def test_admin_create_user(client, admin_user_and_token):
    res = client.post(
        "/api/auth/users",
        json={"email": "createdbyadmin@example.com", "password": "password123"},
        headers=admin_user_and_token["headers"],
    )
    assert res.status_code == 200
    assert res.json()["email"] == "createdbyadmin@example.com"
    assert res.json()["role"] == "USER"
