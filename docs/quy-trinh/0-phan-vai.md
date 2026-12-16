# 0. Phân vai Claude ↔ Codex (ChatGPT)

Đọc khi: bắt đầu một đợt việc có cả hai AI. Nguyên tắc: **một bên làm, bên kia chấm**. Không để một AI tự làm rồi tự chấm.

## Ai làm gì

| Việc | Claude (Claude Code) | Codex CLI (ChatGPT) |
| --- | --- | --- |
| Điều phối, chia việc, giữ tiến độ | **Làm** | |
| Thế giới, nhân vật, dàn ý, kịch bản, lời thoại | **Viết** | **Chấm** logic, độ dễ hiểu, đọc như người mới |
| Bản mẫu nhân vật, vẽ khung | Viết prompt (script tự ghép), xem tờ tổng hợp | **Vẽ** (`image_gen`) |
| Soát tranh: đúng nhân vật, đúng mood | Xem tờ tổng hợp | **Chấm** khi cần ý kiến thứ hai |
| Đặt bong bóng đúng người nói | Viết `x`/`y`, sửa | **Soát** trên ảnh chụp có đánh số |
| Code web, giao diện | **Làm** (có thể giao agent con) | **Chấm** bằng ảnh chụp 390/1440 |
| Tài liệu, bài học | **Cập nhật** | Báo chỗ khó hiểu khi đọc |

Lý do chia vậy: Codex vẽ được (không cần khóa API) và là người chấm "lạ mắt"; Claude giữ ngữ cảnh dài và sửa code, sửa chữ nhanh.

## Giao việc cho nhau

**Claude → Codex (vẽ):** chạy script, không viết prompt tay.
```bash
[TRUYEN=<slug>] bash tools/ve-anh/ve.sh <chương>      # một chương
CHI=gio-nguoc bash tools/ve-anh/ve-con-thieu.sh 5     # mọi khung còn thiếu, 5 luồng song song (DOI=1: vẽ đôi tiết kiệm credit)
```

**Claude → Codex (chấm):** thư mục tạm chỉ chứa thứ cần chấm, chế độ chỉ đọc, prompt mẫu ở `5-cham-diem.md`.
```bash
codex exec -s read-only --skip-git-repo-check -C <thư mục tạm> [-i ảnh.png ...] - < p.txt
```
Yêu cầu trả lời theo định dạng máy đọc được (`[chương.khung] ... | lý do`), để Claude áp sửa bằng script.

**Codex → Claude:** khi người dùng làm việc trực tiếp với ChatGPT/Codex, giao lại cho Claude bằng prompt:
```
Dự án ~/bong-toon. Đọc docs/README.md, rồi docs/quy-trinh/<file liên quan>.
Codex đã: <việc đã làm, file đã đổi>. Cần Claude: <việc>. Xong chạy npm run build, chụp 390/1440, báo lại.
```

**Người dùng → AI bất kỳ:** prompt mẫu cuối `docs/README.md`.

## Song song

- Được chạy cùng lúc: một lượt vẽ (Codex) + viết chữ truyện khác (Claude) + sửa giao diện (agent khác). Mỗi bên một vùng file, ghi rõ trong lời giao việc.
- Vẽ song song: chỉ qua `bash tools/ve-anh/ve-con-thieu.sh <số luồng>` (mặc định 3): mỗi chương bị khoá (`out/.dang-ve`), không bao giờ hai luồng vẽ trùng một chương; ảnh không lẫn vì mỗi phiên Codex có thư mục `generated_images/<mã phiên>` riêng. Hết credit/hạn mức thì mọi luồng dừng. Không gọi `ve.sh` tay cho chương đang bị khoá.
- Không sửa tại chỗ file `.sh` đang chạy: ghi file mới rồi `mv` đè lên.
- Cần deploy khi agent khác đang sửa dở thư mục làm việc: commit phần của mình rồi `bash scripts/deploy-sach.sh` (bản sao gọn ~80 MB đúng HEAD). **Không** `git worktree add` đầy đủ: kéo theo toàn bộ PNG gốc, từng làm đầy ổ.

## Tiết kiệm token

- Đưa người chấm bản in gọn (thoại 1 dòng/câu, ảnh nhỏ), không đưa cả repo.
- AI mới chỉ đọc `docs/README.md` + file nó trỏ tới.
- Xóa `~/.codex/sessions` và `generated_images` sau mỗi đợt vẽ.
