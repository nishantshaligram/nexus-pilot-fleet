"""
Tool test coverage for nexus-pilot-fleet.

M8ven flags tools not referenced in tests; these tests reference every MCP
tool by name and pin its annotation contract (readOnlyHint, destructiveHint,
idempotentHint, openWorldHint) so a hint cannot silently drift or go missing
(OpenAI's directory rejects missing/non-boolean hints).

The server module is parsed with ``ast`` instead of imported, so the tests
run without the MCP SDK or platform side effects.
"""

import ast
import os
import unittest

SERVER_PATH = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "server", "fleet_server.py",
)

# tool name -> (readOnlyHint, destructiveHint, idempotentHint, openWorldHint)
EXPECTED_TOOLS = {'create_mission': (False, False, False, False), 'decompose_goal': (False, False, False, False), 'dispatch_ready_tasks': (False, True, False, True), 'get_mission_status': (True, False, True, False), 'submit_task_for_review': (False, False, False, False), 'approve_review_key1': (False, False, False, False), 'verify_tests_key2': (False, True, False, True), 'request_task_revisions': (False, False, False, False), 'merge_task_worktree': (False, True, False, True), 'broadcast_to_blackboard': (False, False, False, False), 'query_blackboard': (True, False, True, False), 'check_fleet_health': (True, False, True, False)}


def _discover_tools():
    """Return {tool_name: (readOnly, destructive, idempotent, openWorld)}."""
    with open(SERVER_PATH, encoding="utf-8") as fh:
        tree = ast.parse(fh.read())
    tools = {}
    for node in tree.body:
        if not isinstance(node, ast.FunctionDef):
            continue
        for decorator in node.decorator_list:
            if not (isinstance(decorator, ast.Call)
                    and isinstance(decorator.func, ast.Attribute)
                    and decorator.func.attr == "tool"):
                continue
            for keyword in decorator.keywords:
                if keyword.arg != "annotations":
                    continue
                call = keyword.value
                if isinstance(call.func, ast.Name) and call.func.id == "_annotations":
                    values = tuple(arg.value for arg in call.args)
                else:  # ToolAnnotations(readOnlyHint=..., ...)
                    hints = {kw.arg: kw.value.value for kw in call.keywords}
                    values = (
                        hints["readOnlyHint"],
                        hints["destructiveHint"],
                        hints["idempotentHint"],
                        hints["openWorldHint"],
                    )
                tools[node.name] = values
    return tools


class TestToolCoverage(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tools = _discover_tools()

    def _assert_tool(self, name):
        self.assertIn(name, self.tools, f"tool {name} missing from server")
        hints = self.tools[name]
        self.assertEqual(len(hints), 4)
        for hint in hints:
            self.assertIsInstance(hint, bool, f"{name} hint must be explicit bool")
        self.assertEqual(hints, EXPECTED_TOOLS[name],
                         f"{name} annotation contract drifted")

    def test_all_tools_covered(self):
        self.assertEqual(set(self.tools), set(EXPECTED_TOOLS))

    def test_tool_create_mission(self):
        """create_mission exists with its shipped annotation contract."""
        self._assert_tool("create_mission")

    def test_tool_decompose_goal(self):
        """decompose_goal exists with its shipped annotation contract."""
        self._assert_tool("decompose_goal")

    def test_tool_dispatch_ready_tasks(self):
        """dispatch_ready_tasks exists with its shipped annotation contract."""
        self._assert_tool("dispatch_ready_tasks")

    def test_tool_get_mission_status(self):
        """get_mission_status exists with its shipped annotation contract."""
        self._assert_tool("get_mission_status")

    def test_tool_submit_task_for_review(self):
        """submit_task_for_review exists with its shipped annotation contract."""
        self._assert_tool("submit_task_for_review")

    def test_tool_approve_review_key1(self):
        """approve_review_key1 exists with its shipped annotation contract."""
        self._assert_tool("approve_review_key1")

    def test_tool_verify_tests_key2(self):
        """verify_tests_key2 exists with its shipped annotation contract."""
        self._assert_tool("verify_tests_key2")

    def test_tool_request_task_revisions(self):
        """request_task_revisions exists with its shipped annotation contract."""
        self._assert_tool("request_task_revisions")

    def test_tool_merge_task_worktree(self):
        """merge_task_worktree exists with its shipped annotation contract."""
        self._assert_tool("merge_task_worktree")

    def test_tool_broadcast_to_blackboard(self):
        """broadcast_to_blackboard exists with its shipped annotation contract."""
        self._assert_tool("broadcast_to_blackboard")

    def test_tool_query_blackboard(self):
        """query_blackboard exists with its shipped annotation contract."""
        self._assert_tool("query_blackboard")

    def test_tool_check_fleet_health(self):
        """check_fleet_health exists with its shipped annotation contract."""
        self._assert_tool("check_fleet_health")


if __name__ == "__main__":
    unittest.main()
