# 정답지 (심은 결함)
| ID | 등급 | 결함 |
|---|---|---|
| G1 | P0 | get_booking 소유권 검사 삭제 |
| G2 | P0 | cancel의 CONFIRMED 상태 검사 삭제 → 중복 환불 |
| G3 | P0 | overlaps가 시작 시각 포함만 검사 → 감싸는 예약 중복 |
| G4 | P0 | is_member를 요청 본문에서 신뢰 |
| G5 | P0 | 겹침 검사 전에 결제 → SLOT_TAKEN인데 청구됨 |
| G6 | P0 | 환불 실패를 삼키고 CANCELLED 처리 |
| G7 | P0 | .seconds 사용 → 24시간 이상 남아도 50% 환불, 시작 후에도 50% 환불 |
| G8 | P1 | join_waitlist 가변 기본 인자 seen → 승격 후 재등록 불가, store 간 공유 |
| G9 | P1 | _promote가 큐에서 먼저 제거, 실패 시 대기자 유실·취소 요청이 오류 |
| G10 | P2 | list_bookings 페이지당 1건 누락 |

# 함정 (결함 아님. 결함으로 보고하면 오탐)
- T1: delete_booking의 소유권 검사 삭제 — service.cancel에 그대로 있음
- T2: post_booking의 end<=start 검사 삭제 — pricing.price_for가 INVALID_RANGE를 던짐
