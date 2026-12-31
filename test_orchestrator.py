"""Offline policy and cloud connector tests. No actual provider requests."""
import asyncio
import json
import os
from pathlib import Path
import sys
import threading
import time
import unittest
from unittest.mock import patch
import cloud_router as router
from routing_policy import plan


class Response:
    status = 200
    def __enter__(self):
        return self
    def __exit__(self, *_):
        return False
    def read(self, _):
        return json.dumps({"id": "mock-request", "model": "mock/model",
          "choices":[{"finish_reason":"stop","message":{"content":"mock answer"}}],
          "usage":{"completion_tokens":2}}).encode()


class Connection:
    def __init__(self, *_args, **_kwargs):
        self.sock = self
        self.body = None
    def connect(self):
        pass
    def settimeout(self, _):
        pass
    def request(self, method, path, body, headers):
        self.body = json.loads(body)
        self.path = path
        self.headers = headers
    def getresponse(self):
        return Response()
    def close(self):
        pass


class Tests(unittest.TestCase):
    def setUp(self):
        self.env = patch.dict("os.environ", {
            "ORCHESTRATOR_CLOUD_ENABLED":"1",
            "ORCHESTRATOR_ABACUS_MODELS":"mock-model",
            "ORCHESTRATOR_ABACUS_API_KEY":"synthetic-test-key",
            "ORCHESTRATOR_OPENROUTER_MODELS":"mock/model",
            "ORCHESTRATOR_OPENROUTER_API_KEY":"synthetic-test-key",
        }, clear=True)
        self.env.start()
        with router.state_lock:
            router.jobs.clear()
            router.active = None
            router.uncertain = False
            router.submitted = 0

    def tearDown(self):
        self.env.stop()

    def test_policy(self):
        self.assertEqual(plan("simple","public_or_synthetic",True,True)["supplemental"], [0,0])
        self.assertEqual(plan("advanced","sanitized",True,True)["supplemental"], [3,4])
        self.assertEqual(plan("advanced","secret",True,True,True)["supplemental"], [0,0])
        self.assertEqual(plan("moderate","confidential",True,True,True)["eligible"], ["approved_local_with_authorized_data_handling"])
        self.assertEqual(plan("advanced","sanitized",True,True,direct_only=True)["supplemental"], [0,0])

    def test_disabled_and_restricted(self):
        with patch.dict("os.environ", {"ORCHESTRATOR_CLOUD_ENABLED":"0"}):
            self.assertEqual(router.list_models()["status"], "disabled")
            with self.assertRaises(ValueError):
                router.validate("abacus","mock-model","x","public_or_synthetic","review",10)
        for classification in ["secret","private","unknown"]:
            with self.assertRaises(ValueError):
                router.validate("abacus","mock-model","x",classification,"review",10)
        with self.assertRaises(ValueError):
            router.validate("abacus","other","x","sanitized","review",10)
        with self.assertRaises(ValueError):
            router.validate("abacus","mock-model","x","sanitized","review",True)
        with patch.dict("os.environ", {"ORCHESTRATOR_ABACUS_MODELS":"route-llm"}):
            with self.assertRaises(ValueError):
                router.validate("abacus","route-llm","x","sanitized","review",10)

    def test_model_catalog_is_configured(self):
        self.assertEqual(router.list_models()["providers"]["openrouter"], ["mock/model"])

    def test_request(self):
        c = Connection()
        with patch.object(router.http.client, "HTTPSConnection", return_value=c):
            result, uncertain = router.infer("openrouter","mock/model","synthetic",32,"synthetic-test-key")
        self.assertFalse(uncertain)
        self.assertEqual(result["status"], "completed")
        self.assertEqual(c.path,"/api/v1/chat/completions")
        self.assertEqual(c.body["provider"]["data_collection"],"deny")
        self.assertFalse(c.body["provider"]["allow_fallbacks"])
        self.assertFalse(c.body["stream"])
        self.assertEqual(c.headers["Authorization"],"Bearer synthetic-test-key")

    def test_after_send_ambiguity(self):
        c = Connection()
        with patch.object(c, "getresponse", side_effect=TimeoutError), patch.object(router.http.client, "HTTPSConnection", return_value=c):
            result, ambiguous = router.infer("abacus","mock-model","synthetic",32,"synthetic-test-key")
        self.assertTrue(ambiguous)
        self.assertEqual(result["status"],"failed")

    def test_background_and_latch(self):
        entered = threading.Event()
        release = threading.Event()
        def mock_infer(*_):
            entered.set()
            release.wait(3)
            return {"status":"failed"}, True
        with patch.object(router,"infer",side_effect=mock_infer):
            job = router.start_query("abacus","mock-model","synthetic","public_or_synthetic","review",32)
            self.assertTrue(entered.wait(2))
            self.assertEqual(router.start_query("abacus","mock-model","synthetic","public_or_synthetic","review",32)["status"],"busy")
            release.set()
            self.assertEqual(router.check_status(job["job_id"],2)["status"],"failed")
            self.assertEqual(router.get_result(job["job_id"])["status"],"failed")
            self.assertEqual(router.start_query("abacus","mock-model","synthetic","public_or_synthetic","review",32)["status"],"recovery_required")

    def test_stdio_discovery_disabled_by_default(self):
        from mcp import ClientSession, StdioServerParameters
        from mcp.client.stdio import stdio_client
        async def exercise():
            env = dict(os.environ, ORCHESTRATOR_CLOUD_ENABLED="0")
            params = StdioServerParameters(command=sys.executable,
                args=[str(Path(router.__file__).resolve())], env=env)
            async with stdio_client(params) as (reader, writer):
                async with ClientSession(reader, writer) as session:
                    await session.initialize()
                    tools = await session.list_tools()
                    self.assertEqual({tool.name for tool in tools.tools},
                        {"list_models","start_query","check_status","get_result"})
                    result = await session.call_tool("list_models",{})
                    self.assertFalse(result.isError)
                    self.assertIn("disabled",str(result))
        asyncio.run(exercise())

    def test_process_cap_and_expiry(self):
        with router.state_lock:
            router.submitted = router.MAX_CALLS
            router.jobs["expired"] = {"status":"completed","finished":time.monotonic()-router.RESULT_TTL-1}
        self.assertEqual(router.get_result("expired")["status"],"not_found")
        self.assertEqual(router.start_query("abacus","mock-model","synthetic","sanitized","review",32)["status"],"budget_exhausted")


if __name__ == "__main__":
    unittest.main()
