import unittest

from fastapi.testclient import TestClient

from src.app import activities, app


class UnregisterTests(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(app)
        self.activity_name = "Test Activity"
        self.email = "student+test@example.com"
        activities[self.activity_name] = {
            "description": "Test",
            "schedule": "Test",
            "max_participants": 3,
            "participants": [self.email, "other@example.com"],
        }

    def tearDown(self):
        del activities[self.activity_name]
        self.client.close()

    def test_unregister_removes_only_the_selected_participant(self):
        response = self.client.delete(
            f"/activities/{self.activity_name}/signup", params={"email": self.email}
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(activities[self.activity_name]["participants"], ["other@example.com"])
        self.assertEqual(
            self.client.get("/activities").json()[self.activity_name]["participants"],
            ["other@example.com"],
        )

    def test_unknown_activity_or_participant_returns_404(self):
        for activity, email in [
            ("Missing Activity", self.email),
            (self.activity_name, "missing@example.com"),
        ]:
            with self.subTest(activity=activity, email=email):
                response = self.client.delete(
                    f"/activities/{activity}/signup", params={"email": email}
                )
                self.assertEqual(response.status_code, 404)

        self.assertEqual(
            activities[self.activity_name]["participants"],
            [self.email, "other@example.com"],
        )


if __name__ == "__main__":
    unittest.main()
