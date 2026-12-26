import os
import unittest
from datetime import datetime, timedelta, timezone
from types import SimpleNamespace
from unittest.mock import MagicMock

# Synthetic configuration, no provider access or database connection.
os.environ.update({
    "SECRET_KEY": "test-only-" + "x" * 40,
    "POSTGRES_USER": "test", "POSTGRES_PASSWORD": "test",
    "POSTGRES_SERVER": "127.0.0.1", "POSTGRES_PORT": "5433",
    "POSTGRES_DB": "test", "REDIS_URL": "redis://127.0.0.1:6379",
    "QDRANT_HOST": "127.0.0.1", "QDRANT_PORT": "6333",
})

import jwt
from fastapi import HTTPException
from app.api.endpoints.auth import get_current_user
from app.core.security import create_access_token
from app.core.config import settings

class AuthTests(unittest.TestCase):
    def setUp(self):
        self.db = MagicMock()
        self.user = SimpleNamespace(email="demo@example.test", is_active=True)
        self.db.query.return_value.filter.return_value.first.return_value = self.user

    def test_valid(self):
        self.assertIs(get_current_user(create_access_token(self.user.email), self.db), self.user)

    def test_invalid_tokens(self):
        now = datetime.now(timezone.utc)
        invalid = [
            "not-a-token",
            jwt.encode({"sub":self.user.email,"exp":now+timedelta(minutes=5)}, "wrong-signing-secret", algorithm="HS256"),
            jwt.encode({"sub":self.user.email,"exp":now-timedelta(minutes=1)}, settings.SECRET_KEY, algorithm="HS256"),
            jwt.encode({"sub":self.user.email}, settings.SECRET_KEY, algorithm="HS256"),
        ]
        for token in invalid:
            with self.subTest(token_type=token[:3]), self.assertRaises(HTTPException) as error:
                get_current_user(token, self.db)
            self.assertEqual(error.exception.status_code, 401)

    def test_inactive_or_missing(self):
        token = create_access_token(self.user.email)
        for user in (None, SimpleNamespace(is_active=False)):
            self.db.query.return_value.filter.return_value.first.return_value = user
            with self.assertRaises(HTTPException) as error:
                get_current_user(token, self.db)
            self.assertEqual(error.exception.status_code, 401)
