# Nghĩa Toon

Web đọc truyện tranh cuộn dọc tiếng Việt, nhiều truyện, nhiều thể loại. Astro 7, web tĩnh, không backend, deploy GitHub Pages.

- Web: https://nghia23d.github.io/bong-toon/
- Truyện: Ai Nhốt Gió?, Tin Nhắn Lúc 23 Giờ 11, Dấu Giày Dưới Đáy Biển, Mười Ngày Cuối Làm Vợ Chàng, Hổ Phải Thua, Thuê Anh Xin Lỗi Em (trọn bộ).
- Kịch bản do AI viết theo quy trình trong `docs/`. Tranh do Codex vẽ, riêng Dấu Giày Dưới Đáy Biển vẽ bằng model chạy trên máy Mac.

```bash
npm install
npm run dev              # xem ở máy
npm run check            # kiểm tra nhất quán chữ (build, deploy tự chạy)
npm run build            # dựng ra dist/
DRAFT=1 npm run build    # như trên, hiện cả truyện nháp
npm run deploy           # build rồi đẩy lên nhánh gh-pages
```

**Tài liệu: bắt đầu từ [docs/README.md](docs/README.md).** Luật cho AI: [AGENTS.md](AGENTS.md).
