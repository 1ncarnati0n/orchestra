---
name: han_gul
description: 한국어 글의 문체 바꾸기(이다체 ↔ 합니다체 · 해요체), 교정교열, 이오덕식 쉬운 우리말 다듬기. 한국어 문서 · README · 글을 고치거나 새로 쓸 때, "합니다체로", "교정", "다듬어", "자연스럽게" 같은 요청에 쓴다. (Korean speech-level conversion, proofreading, and plain-Korean editing after 이오덕.)
argument-hint: "[문체 | 교정 | 다듬기] [합니다체 | 해요체 | 이다체] <파일 · 글>"
---

# han_gul — 한국어 문체 · 교정 · 다듬기

Edit Korean prose so it reads like natural, plain spoken Korean, without changing what it says. The guiding idea comes from 이오덕: write the way people actually speak, in easy words, honestly and precisely. Reply to the user in Korean.

## 1. Pick the level (do only what was asked)

| Level | Trigger words | What you change |
|---|---|---|
| **문체** | "합니다체로", "해요체로", "말투만" | Sentence endings only, to one consistent speech level. Rules: `references/munche.md` |
| **교정** (default) | "교정", "고쳐", "맞춤법", "자연스럽게" | 문체 if asked + **A and B rules** in `references/rules.md` (errors and clear padding) |
| **다듬기** | "다듬어", "이오덕식", "쉬운 말로", "우리말로" | 교정 + list **C rules** as suggestions. Apply C only when the user says to |

If the target speech level is unclear (합니다체? 해요체?), infer it from the request or the surrounding documents; if still unclear, ask once. Never raise the level on your own: a 문체 request does not license word changes.

## 2. Procedure

1. **Read the whole text first.** Note the genre (README, report, essay, UI copy, letter), the reader, and the current speech level. 이오덕's order: look at what the text says and whether it is true and clear, then at sentences.
2. **Find what must not change** (section 3) before editing anything.
3. **Edit sentence by sentence**, from the most certain rule to the least: A (must) → B (default) → C (suggest only).
4. **Prefer the smallest edit that fixes the problem** (drop the doubled part, move the actor to subject). If fixing needs a new word or a restructured sentence, make it a suggestion instead.
5. **Check meaning after each edit.** If an edit could shift meaning, nuance, or a technical term, do not apply it; list it as a suggestion with the reason.
6. **Reader check** (교정 · 다듬기). Read the result as if aloud, to someone outside the field (이오덕: write as if telling it to a grandmother who cannot read). Look for three things: a word whose meaning splits or vanishes when only heard (`3연패`, `심심한 사과`), a sentence nobody would say, and a vague feeling word with no fact behind it. Fix the first only when context settles the meaning, otherwise ask; list the other two as suggestions unless an A or B rule covers them.
7. **Report** (section 5).

For generated documents, edit the **source**, not the output (for example a YAML file plus the renderer's fixed strings), then regenerate.

## 3. Never change

- **Quotations, cited text, other people's sentences, dialogue, poems.** 이오덕: quote as written.
- **Code, commands, paths, identifiers, URLs, version numbers, numbers and units.**
- **Fixed strings other tools or graders look for.** In this plugin: `의도 카드 (확인됨)`, `[말함]` · `[추론]` · `[확인]`, `단독 처리:`, `에이전트 N개`, and the output of `contrast.py`. When unsure whether a string is matched by code, grep for it first.
- **Example output inside code blocks** (it shows what a program prints).
- **Technical terms, proper nouns, established loanwords** (결혼, 약속, 모델, 에이전트). At most suggest an easier word, once, in 다듬기.
- **Words the current 표준국어대사전 lists**, just because 이오덕 disliked them (`-었었-`, `불리다`, `접하다`, 부사 `보다`, `먹거리`). They are C at most.
- **Dialect and the writer's own voice** when it carries meaning. Everyone has writing habits; do not replace them with yours. 이오덕 warned that turning living speech into "proper" words kills it.
- **Headings, table header cells, and noun-phrase fragments** (`빠른 읽기 전용 탐색`, `측정 전`) during a 문체 change: they have no sentence ending to convert.

## 4. How to explain an edit

- Give the reason in plain terms: **어색하다, 군더더기다, 뜻이 흐리다, 사전에 없는 꼴이다, 입으로는 안 하는 말이다.**
- Do **not** justify edits with "일본말이라서" or "영어 번역투라서" alone. Origin claims differ between sources (see `references/rules.md`); awkwardness and padding are what matter.
- Treat your rewrite as **one possible version**, not the only right one. 이오덕 offered rewrites "as an example" and warned that most edits by others are wrong edits.

## 5. Report format

After the edited text (or after editing the file), report in Korean:

```
바꾼 곳: N곳 (문체 n · 교정 n)
| 전 | 후 | 이유 | 등급 |
제안 (적용 안 함): C 등급 · 뜻이 바뀔 수 있는 것
건드리지 않은 것: 인용 · 코드 · 고정 문자열 등, 있으면 한 줄
```

For long documents, show a few representative rows and the counts, not every change.

## 6. When writing new Korean text

Use the same rules from the start: pick one speech level, prefer the word you would say aloud (`쓴다` over `사용한다`, `곳` over `장소` when nothing is lost), put the concrete fact before the comment on it, keep sentences short, and do not decorate. Technical accuracy beats purity: keep the precise term when the plain word would blur it.

## References

- `references/munche.md` — 문체 바꾸기 rules and traps (이다체 · 합니다체 · 해요체)
- `references/rules.md` — 교정 rules in tiers A · B · C, with the source and strength of each
- `references/ioduk.md` — 이오덕's principles and his own before → after examples from 『이오덕의 글쓰기』 (quoted with permission; not covered by the MIT license), plus a summary of his other books and what we do not follow
