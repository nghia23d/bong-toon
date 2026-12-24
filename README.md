# Nghĩa Toon

Web đọc truyện tranh cuộn dọc tiếng Việt, nhiều truyện, nhiều thể loại. Astro 7, web tĩnh, không backend, deploy GitHub Pages.

- Web: https://nghia23d.github.io/bong-toon/
- Truyện: Gió Ngược, Hương Cuối, Chạy Trước Biển, Mười Ngày Hưu Thư, Hổ Phải Thua (trọn bộ); Thuê Anh Xin Lỗi Em (đang ra).
- Kịch bản do AI viết theo quy trình trong `docs/`. Tranh do Codex vẽ, riêng Chạy Trước Biển vẽ bằng model chạy trên máy Mac.

```bash
npm install
npm run dev              # xem ở máy
npm run check            # kiểm tra nhất quán chữ (build, deploy tự chạy)
npm run build            # dựng ra dist/
DRAFT=1 npm run build    # như trên, hiện cả truyện nháp
npm run deploy           # build rồi đẩy lên nhánh gh-pages
```

**Tài liệu: bắt đầu từ [docs/README.md](docs/README.md).** Luật cho AI: [AGENTS.md](AGENTS.md).
