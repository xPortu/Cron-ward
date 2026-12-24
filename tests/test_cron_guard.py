import sys
import unittest
from cron_guard import run_with_guard


class TestCronGuard(unittest.TestCase):
    def test_successful_command(self):
        report = run_with_guard([sys.executable, "-c", "print('ok')"], retries=1, timeout=5.0, backoff=0.01)
        self.assertEqual(report["status"], "success")
        self.assertEqual(report["exit_code"], 0)
        self.assertEqual(report["attempts"], 1)

    def test_failing_command_exhausts_retries(self):
        report = run_with_guard([sys.executable, "-c", "import sys; sys.exit(2)"], retries=2, timeout=5.0, backoff=0.01)
        self.assertEqual(report["status"], "failed")
        self.assertEqual(report["exit_code"], 2)
        self.assertEqual(report["attempts"], 3)

    def test_timeout_command(self):
        report = run_with_guard([sys.executable, "-c", "import time; time.sleep(2)"], retries=0, timeout=0.1, backoff=0.01)
        self.assertEqual(report["status"], "failed")
        self.assertEqual(report["exit_code"], 124)
        self.assertEqual(report["error"], "timeout_expired")


if __name__ == "__main__":
    unittest.main()

