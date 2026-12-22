import pytest


def test_unregister_removes_only_the_selected_participant(client, activity_data):
    # Arrange
    activity_name = "Test Activity"
    email = "student+test@example.com"

    # Act
    response = client.delete(
        f"/activities/{activity_name}/signup", params={"email": email}
    )

    # Assert
    assert response.status_code == 200
    assert response.json() == {"message": f"Unregistered {email} from {activity_name}"}
    assert activity_data[activity_name]["participants"] == ["other@example.com"]
    assert client.get("/activities").json()[activity_name]["participants"] == [
        "other@example.com"
    ]


@pytest.mark.parametrize(
    ("activity_name", "email", "detail"),
    [
        ("Missing Activity", "student+test@example.com", "Activity not found"),
        ("Test Activity", "missing@example.com", "Student not signed up for this activity"),
    ],
)
def test_unknown_activity_or_participant_returns_404(
    client, activity_data, activity_name, email, detail
):
    # Arrange
    original_participants = activity_data["Test Activity"]["participants"].copy()

    # Act
    response = client.delete(
        f"/activities/{activity_name}/signup", params={"email": email}
    )

    # Assert
    assert response.status_code == 404
    assert response.json() == {"detail": detail}
    assert activity_data["Test Activity"]["participants"] == original_participants
