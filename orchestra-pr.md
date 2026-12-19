## Summary

```text
Codex 공개 스킬 4개
  → CODEX.md (도구, 위임, 모델 선택)
  → 기존 skills/ 및 agents/ 문서
```

## Evidence

- **Before** Codex 설치 설정이 없었고 초기 설치 시 Claude의 SessionStart 훅까지 등록됐습니다.
- **After** Codex CLI 0.175.0에서 `python3 scripts/check_codex.py`를 실행해 임시 설치, 공개 스킬 4개 등록, 참조 파일 존재, Claude 훅 제외를 확인했습니다. 모델의 실제 작업 수행은 검증하지 않았습니다.

## Merge Danger

**Door** Two-way

추가된 Codex 설정과 문서를 되돌릴 수 있습니다.

**Blast Radius** Codex

Claude Code의 기존 설정과 공통 절차는 그대로 유지합니다.
