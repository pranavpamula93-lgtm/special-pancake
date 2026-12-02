from fastapi.testclient import TestClient
from ..controllers import customers as controller
from ..main import app
import pytest
from ..models import customers as model

# Create a test client for the app
client = TestClient(app)


@pytest.fixture
def db_session(mocker):
    return mocker.Mock()


def test_create_customer(db_session):
    # Create a sample customer
    customer_data = {
        "customer_name": "John Doe",
        "email": "john.doe@gmail.com",
        "phone_number": 7044929390,
        "address": "638 Jefferson Ln"
    }

    customer_object = model.Customers(**customer_data)

    # Call the create function
    created_customer = controller.create(db_session, customer_object)

    # Assertions
    assert created_customer is not None
    assert created_customer.customer_name == "John Doe"
    assert created_customer.phone_number == 7044929390
    assert created_customer.email == "john.doe@gmail.com"
    assert created_customer.address == "638 Jefferson Ln"