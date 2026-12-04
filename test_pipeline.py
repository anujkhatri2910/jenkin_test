def test_addition():
    assert 2 + 3 == 5


def test_message():
    message = "Jenkins Pipeline"
    assert message == "Jenkins Pipeline"


def test_flask():
    from flask import Flask

    app = Flask(__name__)

    @app.route("/")
    def home():
        return "Hello Jenkins"

    with app.test_client() as client:
        response = client.get("/")

        assert response.status_code == 200
        assert response.data == b"Hello Jenkins"