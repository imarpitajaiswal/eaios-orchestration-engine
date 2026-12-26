import os
import unittest
from types import SimpleNamespace
from unittest.mock import MagicMock, patch
os.environ.update({
    "SECRET_KEY":"test-only-"+"x"*40, "POSTGRES_USER":"test", "POSTGRES_PASSWORD":"test",
    "POSTGRES_SERVER":"127.0.0.1", "POSTGRES_PORT":"5433", "POSTGRES_DB":"test",
    "REDIS_URL":"redis://127.0.0.1:6379", "QDRANT_HOST":"127.0.0.1", "QDRANT_PORT":"6333",
    "GROQ_API_KEY":"synthetic-test-only"
})
from fastapi import FastAPI
from fastapi.testclient import TestClient
from langchain_core.messages import AIMessage
from app.api.routes import router
from app.agents import graph
from app.core.security import create_access_token
from app.db.database import get_db

class ChatTests(unittest.TestCase):
    def test_authenticated_chat(self):
        app=FastAPI()
        app.include_router(router,prefix="/api/v1")
        db=MagicMock()
        db.query.return_value.filter.return_value.first.return_value=SimpleNamespace(id=1,email="demo@example.test",is_active=True)
        app.dependency_overrides[get_db]=lambda:db
        headers={"Authorization":"Bearer "+create_access_token("demo@example.test")}
        url="/api/v1/chat/invoke"
        with patch.object(graph,"llm_router") as llm:
            llm.invoke.side_effect=[AIMessage(content="first response"),AIMessage(content="second response")]
            with TestClient(app) as client:
                self.assertEqual(client.post(url,json={"message":"test"}).status_code,401)
                self.assertEqual(client.post(url,json={"message":"test"},headers={"Authorization":"Bearer invalid"}).status_code,401)
                self.assertEqual(client.post(url,json={"message":""},headers=headers).status_code,422)
                for question,expected in [("first question","first response"),("second question","second response")]:
                    response=client.post(url,json={"message":question},headers=headers)
                    self.assertEqual(response.status_code,200,response.text)
                    self.assertEqual(response.json()["response"],expected)
                self.assertEqual(llm.invoke.call_count,2)
                self.assertIn("first question",[m.content for m in llm.invoke.call_args.args[0]])
