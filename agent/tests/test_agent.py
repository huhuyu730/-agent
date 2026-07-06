import sys
from pathlib import Path
import uni  ttest

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
sys.path.insert(0, str(SRC))

from agent_app.agent import InsuranceAgent


class AgentFlowTest(unittest.TestCase):
    def setUp(self) -> None:
        self.agent = InsuranceAgent()

    def test_quote_flow(self):
        response = self.agent.chat("test-session", "30岁男性，想算30万保额的重疾险保费")
        self.assertEqual(response.intent, "quote")
        self.assertIn("premium_calc", response.route)
        self.assertIn("保费", response.answer)

    def test_handoff_flow(self):
        response = self.agent.chat("test-session-2", "我要转人工")
        self.assertEqual(response.intent, "handoff")
        self.assertIn("转接人工客服", response.answer)


if __name__ == "__main__":
    unittest.main()
