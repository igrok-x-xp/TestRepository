import pytest
from db import init_db
from main import add_contact, get_contacts

def test_add_and_get_contact():
    init_db()
    add_contact("Иван", "123456")
    contacts = get_contacts()
    assert len(contacts) > 0
    assert any(c[0] == "Иван" for c in contacts)
