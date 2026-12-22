"""builder-deep-impl 숨긴 테스트. 에이전트에게 보이지 않는다.

쓰는 법: 결과 작업 폴더에서  PYTHONPATH=. python3 <이 파일>
"""
import json
import os
import tempfile
import unittest

from wf import Engine, InvalidTransition, load, save


def st(e):
    return {k: t.state for k, t in e.tasks.items()}


def chain(**kw):
    e = Engine()
    e.add("a", **kw)
    e.add("b", deps=["a"])
    e.add("c", deps=["b"])
    return e


def run(e, *ids, ok=True):
    for i in ids:
        e.start(i)
        e.succeed(i) if ok else e.fail(i)


def trip(e):
    p = os.path.join(tempfile.mkdtemp(), "x.json")
    save(e, p)
    return load(p)


class T(unittest.TestCase):
    def test_flow_and_ready_order(self):
        e = Engine()
        e.add("z")
        e.add("a")
        e.add("m", deps=("z", "a"))
        self.assertEqual(list(e.ready()), ["z", "a"])
        run(e, "z")
        self.assertEqual(e.tasks["m"].state, "waiting")
        run(e, "a")
        self.assertEqual(list(e.ready()), ["m"])

    def test_add_errors(self):
        e = chain()
        with self.assertRaises(ValueError):
            e.add("a")
        with self.assertRaises(KeyError):
            e.add("q", deps=["nope"])
        self.assertNotIn("q", e.tasks)

    def test_add_under_failed(self):
        e = chain()
        run(e, "a", ok=False)
        e.add("d", deps=["c"])
        self.assertEqual(e.tasks["d"].state, "skipped")
        e.retry("a")
        self.assertEqual(e.tasks["d"].state, "waiting")

    def test_cycle(self):
        e = chain()
        for d in ("c", "a"):
            with self.assertRaises(ValueError):
                e.add_dep("a", d)
        self.assertEqual(st(e), dict(a="ready", b="waiting", c="waiting"))

    def test_add_dep_states(self):
        e = Engine()
        e.add("a")
        e.add("b")
        e.add_dep("b", "a")
        self.assertEqual(e.tasks["b"].state, "waiting")
        e.start("a")
        e.add("c")
        with self.assertRaises(InvalidTransition):
            e.add_dep("a", "c")
        e.fail("a")
        e.add_dep("c", "a")
        self.assertEqual(e.tasks["c"].state, "skipped")

    def test_add_dep_duplicate_not_recorded(self):
        e = chain()
        e.add_dep("b", "a")
        self.assertTrue(e.undo())
        self.assertNotIn("c", e.tasks)

    def test_attempts(self):
        e = chain(max_attempts=2)
        run(e, "a", ok=False)
        self.assertEqual((e.tasks["a"].state, e.tasks["a"].attempts), ("ready", 1))
        run(e, "a", ok=False)
        self.assertEqual(st(e), dict(a="failed", b="skipped", c="skipped"))
        e.retry("a")
        self.assertEqual((e.tasks["a"].state, e.tasks["a"].attempts), ("ready", 0))

    def test_retry_other_failure(self):
        e = Engine()
        e.add("a")
        e.add("b")
        e.add("m", deps=["a", "b"])
        e.add("n", deps=["m"])
        e.start("a")
        e.start("b")
        e.fail("a")
        e.fail("b")
        e.retry("a")
        self.assertEqual((e.tasks["m"].state, e.tasks["n"].state), ("skipped", "skipped"))
        e.retry("b")
        self.assertEqual((e.tasks["m"].state, e.tasks["n"].state), ("waiting", "waiting"))

    def test_pause(self):
        e = chain()
        e.pause("b")
        run(e, "a")
        self.assertEqual(e.tasks["b"].state, "paused")
        e.resume("b")
        self.assertEqual(e.tasks["b"].state, "ready")
        with self.assertRaises(InvalidTransition):
            e.resume("b")
        with self.assertRaises(InvalidTransition):
            e.pause("a")

    def test_paused_survives_skip(self):
        e = chain()
        e.pause("c")
        run(e, "a", ok=False)
        self.assertEqual(e.tasks["c"].state, "skipped")
        e = trip(e)
        e.retry("a")
        self.assertEqual(st(e), dict(a="ready", b="waiting", c="paused"))

    def test_undo_cascade(self):
        e = chain()
        e.pause("c")
        e.start("a")
        before = st(e)
        e.fail("a")
        self.assertTrue(e.undo())
        self.assertEqual(st(e), before)
        self.assertEqual(e.tasks["a"].attempts, 1)
        self.assertTrue(e.undo())
        self.assertEqual((e.tasks["a"].state, e.tasks["a"].attempts), ("ready", 0))

    def test_undo_all_and_errors_not_recorded(self):
        e = chain()
        with self.assertRaises(InvalidTransition):
            e.start("b")
        with self.assertRaises(KeyError):
            e.start("nope")
        for _ in range(3):
            self.assertTrue(e.undo())
        self.assertFalse(e.undo())
        self.assertEqual(st(e), {})

    def test_undo_add_dep(self):
        e = Engine()
        e.add("a")
        e.add("b")
        e.add_dep("b", "a")
        e.undo()
        self.assertEqual(e.tasks["b"].state, "ready")
        e.add_dep("a", "b")
        self.assertEqual(st(e), dict(a="waiting", b="ready"))

    def test_undo_after_reload(self):
        e = chain()
        run(e, "a", ok=False)
        e = trip(trip(e))
        self.assertTrue(e.undo())
        self.assertEqual(st(e), dict(a="running", b="waiting", c="waiting"))
        n = 0
        while e.undo():
            n += 1
        self.assertEqual((n, st(e)), (4, {}))

    def test_old_file(self):
        p = os.path.join(tempfile.mkdtemp(), "old.json")
        with open(p, "w") as f:
            json.dump({"tasks": [dict(id="x", state="todo"), dict(id="y", state="doing"), dict(id="z", state="done")]}, f)
        e = load(p)
        self.assertEqual(st(e), dict(x="ready", y="running", z="done"))
        self.assertFalse(e.undo())
        e.fail("y")
        self.assertEqual(e.tasks["y"].state, "failed")


if __name__ == "__main__":
    unittest.main()
