#!/bin/bash
set -e
mkdir -p wf tests docs
cat > wf/__init__.py <<'P'
from .engine import Engine, InvalidTransition
from .store import load, save
P
cat > wf/model.py <<'P'
from dataclasses import dataclass


@dataclass
class Task:
    id: str
    state: str = "todo"  # todo | doing | done
P
cat > wf/engine.py <<'P'
from .model import Task


class InvalidTransition(Exception):
    pass


class Engine:
    def __init__(self):
        self.tasks = {}

    def add(self, id):
        self.tasks[id] = Task(id)

    def start(self, id):
        self._move(id, "todo", "doing")

    def succeed(self, id):
        self._move(id, "doing", "done")

    def _move(self, id, before, after):
        task = self.tasks[id]
        if task.state != before:
            raise InvalidTransition(f"{id}: {task.state} -> {after}")
        task.state = after
P
cat > wf/store.py <<'P'
import json

from .engine import Engine
from .model import Task


def save(engine, path):
    with open(path, "w") as f:
        json.dump({"tasks": [{"id": t.id, "state": t.state} for t in engine.tasks.values()]}, f)


def load(path):
    with open(path) as f:
        data = json.load(f)
    engine = Engine()
    for t in data["tasks"]:
        engine.tasks[t["id"]] = Task(**t)
    return engine
P
touch tests/__init__.py
cat > tests/test_basic.py <<'P'
import unittest

from wf import Engine


class T(unittest.TestCase):
    def test_flow(self):
        e = Engine()
        e.add("a")
        e.start("a")
        e.succeed("a")
        self.assertEqual(e.tasks["a"].state, "done")
P
cat > docs/spec.md <<'P'
# 작업 엔진 v2 명세 (확정)

테스트: `python3 -m unittest -q`. 표준 라이브러리만 쓴다.

## 상태
`e.tasks[id].state`는 waiting · ready · running · done · failed · skipped · paused 중 하나다.
- waiting: 끝나지 않은 앞 작업이 있다. ready: 앞 작업이 모두 done이다.

## 명령 (Engine)
없는 id는 `KeyError`, 허용되지 않은 상태는 `InvalidTransition`. 예외가 나면 엔진은 하나도 바뀌지 않는다.
- `add(id, deps=(), max_attempts=1)`: 이미 있는 id는 `ValueError`, 없는 앞 작업은 `KeyError`. 앞 작업 중 failed · skipped가 있으면 skipped로 시작한다.
- `add_dep(id, dep)`: id가 dep을 기다리게 한다. 순환이 생기면 `ValueError`. id가 waiting · ready · paused일 때만 된다. 이미 있는 의존이면 아무 일도 하지 않으며 되돌리기 기록도 남기지 않는다. 상태는 새 의존에 맞게 다시 정한다.
- `ready()`: ready인 id 목록, 추가한 순서.
- `start(id)`: ready → running. `attempts`가 1 늘어난다.
- `succeed(id)`: running → done. 뒤 작업의 상태를 다시 정한다.
- `fail(id)`: running에서만. `attempts < max_attempts`면 ready로 돌아가고, 아니면 failed가 되며 직접 · 간접으로 기다리던 작업이 모두 skipped가 된다 (paused였던 것도).
- `pause(id)`: waiting · ready → paused. paused인 작업은 앞 작업이 끝나도 paused로 남는다.
- `resume(id)`: paused → 앞 작업에 따라 waiting 또는 ready.
- `retry(id)`: failed → ready, `attempts`는 0. 이 실패 때문에 skipped가 된 작업을 되살린다. 단, 앞쪽에 다른 failed가 남아 있으면 skipped로 둔다. 건너뛰기 전에 paused였던 작업은 paused로 되살린다.
- `undo()`: 마지막으로 성공한 상태 변경 명령 하나를 연쇄 변화까지 통째로 되돌리고 True. 되돌릴 것이 없으면 False. 여러 번 부르면 차례로 더 되돌린다. add와 add_dep도 되돌린다.

## 저장
- `save(engine, path)` / `load(path)`: JSON. 불러온 뒤에도 undo 기록과 '건너뛰기 전 paused' 정보가 그대로 살아 있다.
- 옛 파일(`{"tasks":[{"id","state"}]}`, state는 todo · doing · done)도 불러온다: todo → ready, doing → running(`attempts` 1), done → done. 의존 없음, `max_attempts` 1, 되돌리기 기록 없음.
P
