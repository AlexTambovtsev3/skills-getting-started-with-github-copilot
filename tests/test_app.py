def test_root_redirects_to_index(client):
    # Arrange
    path = "/"

    # Act
    response = client.get(path, follow_redirects=False)

    # Assert
    assert response.status_code == 307
    assert response.headers["location"] == "/static/index.html"


def test_get_activities_returns_activity_details(client, activity_data):
    # Arrange
    expected = activity_data.copy()

    # Act
    response = client.get("/activities")

    # Assert
    assert response.status_code == 200
    assert response.json() == expected


def test_signup_adds_participant(client, activity_data):
    # Arrange
    activity_name = "Test Activity"
    email = "new+student@example.com"
    original_participants = activity_data[activity_name]["participants"].copy()

    # Act
    response = client.post(
        f"/activities/{activity_name}/signup", params={"email": email}
    )

    # Assert
    assert response.status_code == 200
    assert response.json() == {"message": f"Signed up {email} for {activity_name}"}
    assert activity_data[activity_name]["participants"] == original_participants + [email]
    assert client.get("/activities").json()[activity_name]["participants"] == (
        original_participants + [email]
    )


def test_duplicate_signup_is_rejected(client, activity_data):
    # Arrange
    activity_name = "Test Activity"
    email = "student+test@example.com"
    original_participants = activity_data[activity_name]["participants"].copy()

    # Act
    response = client.post(
        f"/activities/{activity_name}/signup", params={"email": email}
    )

    # Assert
    assert response.status_code == 400
    assert response.json() == {"detail": "Student already signed up for this activity"}
    assert activity_data[activity_name]["participants"] == original_participants


def test_signup_for_unknown_activity_returns_404(client, activity_data):
    # Arrange
    original_participants = activity_data["Test Activity"]["participants"].copy()

    # Act
    response = client.post(
        "/activities/Missing Activity/signup", params={"email": "new@example.com"}
    )

    # Assert
    assert response.status_code == 404
    assert response.json() == {"detail": "Activity not found"}
    assert activity_data["Test Activity"]["participants"] == original_participants
