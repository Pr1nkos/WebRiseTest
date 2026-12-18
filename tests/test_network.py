import unittest
from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[1]


class NetworkPolicy(unittest.TestCase):
    def test_local_default(self):
        config = yaml.safe_load((ROOT / "src/main/resources/application.yaml").read_text(encoding="utf-8"))
        self.assertEqual(config["server"]["address"], "127.0.0.1")

    def test_published_ports(self):
        services = yaml.safe_load((ROOT / "compose.yaml").read_text(encoding="utf-8"))["services"]
        ports = [p for service in services.values() for p in service.get("ports", [])]
        self.assertTrue(ports)
        for port in ports:
            self.assertTrue(port.startswith("127.0.0.1:"), port)
        self.assertEqual(services["webrisetest-app"]["environment"]["SERVER_ADDRESS"], "0.0.0.0")
