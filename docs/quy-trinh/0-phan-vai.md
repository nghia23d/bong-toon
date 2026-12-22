# 0. Phân vai Claude và Codex

Đọc khi: chia việc cho nhiều AI. Nguyên tắc: người làm không tự chấm.

| Việc | Ai |
| --- | --- |
| Điều phối, cốt truyện, kịch bản, code web, tài liệu | Claude (model mạnh) |
| Tìm, đọc, sửa máy móc theo danh sách | agent Claude nhỏ (Haiku, Sonnet) |
| Vẽ | Codex (`ve-con-thieu.sh`), hoặc model trên máy Mac (`ve-may.sh`) |
| Chấm chữ, tranh, giao diện | agent Claude **mới**, chưa biết điểm cũ (`5-cham-diem.md`) |

Codex chỉ vẽ, không chấm (Nghĩa chốt 16/12/2026): credit để dành cho ảnh.

## Chạy song song
- Được chạy cùng lúc: một lượt vẽ, viết chữ truyện khác, sửa giao diện. Mỗi bên một vùng file, ghi rõ khi giao việc.
- Vẽ bằng Codex song song chỉ qua `ve-con-thieu.sh <số luồng>`: mỗi chương có khóa `out/.dang-ve`. Không gọi `ve.sh` tay cho chương đang khóa.
- Vẽ bằng máy Mac: chỉ một lượt mỗi lúc.
- Không sửa tại chỗ file `.sh` đang chạy: ghi file mới rồi `mv` đè lên.
- Cần deploy khi agent khác đang sửa dở: commit phần mình rồi `bash scripts/deploy-sach.sh`. Không `git worktree add` đầy đủ (kéo theo PNG gốc, từng làm đầy ổ).

## Đỡ tốn token
- Người chấm chỉ nhận bản in gọn (thoại một dòng mỗi câu, ảnh nhỏ), không nhận cả repo.
- Việc dài để script tự chạy và ghi log, chỉ đọc log khi xong.
