---
name: retro
description: 지난 대화 기록에서 여러 세션에 걸쳐 되풀이된 실수와 불편을 찾아, 가장 작은 고침을 제안한다. 승인받은 것만 고친다. 사용자가 /retro로 부를 때 쓴다.
argument-hint: "[최근 며칠 | 프로젝트 이름]"
disable-model-invocation: true
---

# Retro

Scope: $ARGUMENTS (default: every project, last 30 days)

Find what the user had to say more than once, and stop it from coming back. Reply in the user's language, in plain words.

## 1. Collect
Run the script. It writes to a file what the user really said and, at the end, the tool errors that came back in 3 or more sessions; it never sends anything anywhere.

`python3 ${CLAUDE_SKILL_DIR}/scripts/user_messages.py --days 30` (`--project <part of name>` to narrow, `--root <dir>` if the records are elsewhere)

Read the **whole** file in pages. Do not grep for complaint words instead: most repeated friction is a polite question ("is it pushed?", "what is this?"), not a complaint.

## 2. Find what repeats
Group messages by the thing the user was missing, not by topic. Look for: corrections, the same question or request again, "it doesn't open / it isn't there" after a report of success, asking for status, asking what a word or number means.

Do the same with the tool errors at the end of the file: keep the ones with a cause that can be removed (a missing package, a command that kills its own shell), not ordinary failing tests.

Keep a group only if it appears in **2 or more sessions**. Open a few of its records (`--show <id> <id> … --file <the file>`, several at once) to see what Claude had said just before, and drop the group if Claude was not the cause.

## 3. Check what already covers it
Read the memory files next to the records, `~/.claude/CLAUDE.md`, the projects' CLAUDE.md, and `~/.claude/settings.json`. Mark each group:
- **no rule**
- **rule in one project only**, and it came back in another
- **rule exists, came back after its date**: more text will not help; prefer a hook, script, or check
- **covered**: not seen since the rule. Leave it out of the proposals

## 4. Propose
At most 5 from what the user said, the most sessions first, then at most 3 tool errors in one short table (error, sessions, cause, fix). For each: what repeats, in how many sessions and projects, two short quotes with dates copied exactly from the file, which mark from step 3, and one smallest fix with its exact wording and place.

Pick the place by reach: one project → that project's memory or CLAUDE.md; several projects → `~/.claude/CLAUDE.md`; must never be missed → a hook or script. Prefer editing an existing rule over adding one.

Then list in one line what you left out and why, and ask which to apply. **Change nothing before the user picks**: no rule, no setting, no draft file. A hook needs only one sentence here (when it fires, what it says); check that it can work after it is picked. Copy quotes from the file; never write a paraphrase inside quotation marks. Quotes stay in this conversation: do not put them in a repository. Delete the two files the script made.

## 5. After approval
Apply only the picked fixes and write today's date next to each, so the next retro can see whether the problem came back.
