from tests.helpers import signup_path


def test_unregister_existing_student_success(client):
    email = "michael@mergington.edu"
    response = client.delete(signup_path("Chess Club"), params={"email": email})

    assert response.status_code == 200
    assert response.json()["message"] == f"Unregistered {email} from Chess Club"

    check_response = client.get("/activities")
    participants = check_response.json()["Chess Club"]["participants"]
    assert email not in participants


def test_unregister_non_member_fails(client):
    response = client.delete(
        signup_path("Chess Club"),
        params={"email": "newstudent@mergington.edu"},
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Student is not signed up for this activity"


def test_unregister_unknown_activity_fails(client):
    response = client.delete(
        signup_path("Nonexistent Club"),
        params={"email": "student@mergington.edu"},
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Activity not found"