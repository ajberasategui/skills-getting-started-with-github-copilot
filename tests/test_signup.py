from tests.helpers import signup_path


def test_signup_new_student_success(client):
    email = "newstudent@mergington.edu"
    response = client.post(signup_path("Chess Club"), params={"email": email})

    assert response.status_code == 200
    assert response.json()["message"] == f"Signed up {email} for Chess Club"

    check_response = client.get("/activities")
    participants = check_response.json()["Chess Club"]["participants"]
    assert email in participants


def test_signup_duplicate_student_fails(client):
    response = client.post(
        signup_path("Chess Club"),
        params={"email": "michael@mergington.edu"},
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Student already signed up for this activity"


def test_signup_unknown_activity_fails(client):
    response = client.post(
        signup_path("Nonexistent Club"),
        params={"email": "student@mergington.edu"},
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Activity not found"