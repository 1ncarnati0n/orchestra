사용자: 주문 취소 API에 부분 환불을 넣자. 환불 단위는 품목별로 해.
Claude: 품목별로 하겠습니다. 배송비는 어떻게 할까요?
사용자: 배송비는 전체 취소일 때만 돌려줘.
Claude: 알겠습니다. 처음에는 refunds 표 없이 orders.refunded_amount 열만 더해 봤는데, 두 번 부분 환불하면 어느 품목인지 알 수 없어 버렸습니다. refund_items 표를 새로 만들었습니다. 브랜치 feat/partial-refund, 커밋 3f2a91c. 설계는 docs/refund.md에 있습니다.
사용자: 결제사 테스트 키는 이거 써: sk_test_9aK2mQ77xYtLp
Claude: .env.local의 PG_TEST_KEY에 넣었습니다. 단위 테스트 14개는 통과했습니다. 결제사 연동 테스트는 샌드박스가 503을 돌려줘서 돌리지 못했습니다.
사용자: 좋아. 푸시는 내가 보고 나서 하자.
Claude: 푸시하지 않고 두겠습니다. 남은 것은 영수증 메일에 환불 품목 표시, 연동 테스트 다시 돌리기입니다.
