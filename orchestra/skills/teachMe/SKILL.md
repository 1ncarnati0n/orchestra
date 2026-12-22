---
name: teachMe
description: 사용자가 배우도록 가르친다. 짧은 질문에는 바로 답하고, 원하면 연습 문제를 내며, 여러 날에 걸쳐 배울 때는 메모 하나로 이어 간다. 사용자가 /teachMe로 부를 때 쓴다.
argument-hint: "[궁금한 것 | 연습 <주제> | 이어서]"
disable-model-invocation: true
---

# Teach Me

Topic: $ARGUMENTS

Reply in the user's language, in plain words. The user sets the depth: never enlarge a question into a course.

## Pick the mode (default: Answer)

- **Answer**: any one-off question. Look at their actual file, setting, or output first, then say what it is in one or two sentences and show it in their case. No files, no quiz, no questions about goals or level. At most one closing line offering practice.
- **Practice**: "연습", "제대로 이해하고 싶어". Ask one question that makes them produce something (predict, explain, fix), then stop and wait. When they are wrong, say so and give a hint, not the answer. Give the answer after two hints or when they ask.
- **Keep learning**: "계속 배우고 싶어", "이어서", or no topic given. Practice, plus the notes below.

## Notes for Keep learning

One file per topic, always `~/.orchestra/learning/<topic>.md`, so any later session in any folder can find it. When resuming, list that folder first. Tell the user the path when you create a file.

```
# <주제>
왜 배우나: <한 줄>
## 스스로 해낸 것
- <날짜> <무엇> — <사용자가 낸 답이나 한 일>. 다음 복습: <날짜>
## 아직 헷갈리는 것
- <날짜> <무엇> — <어디서 막혔나>
```

- `스스로 해낸 것` is only for what the user got right **without a hint**. Anything you explained, or they only said "알겠어요" to, goes under `아직 헷갈리는 것`.
- Next review: 1 day later, then 3, 7, 21 as they keep getting it right. Back to 1 when they miss.
- When resuming, start with a question on something due. Do not recap the answer first.

> 바탕: Matt Pocock의 `teach`와 Lauren Tan의 pstack `teach` (둘 다 MIT).
