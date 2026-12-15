// Thông tin chung của web, sửa ở đây thì mọi trang tự cập nhật.
export const SITE = {
  name: 'Nghĩa Toon',
  slogan: 'Một chương nữa thôi… rồi ngủ.',
  lead: 'Truyện tranh cuộn dọc tiếng Việt, đọc miễn phí.',
  description: 'Nghĩa Toon là web đọc truyện tranh cuộn dọc (webtoon) tiếng Việt: truyện gốc, đọc miễn phí, mượt trên điện thoại và máy tính.',
  url: 'https://nghia23d.github.io', // đổi thành tên miền thật khi có (canonical, sitemap, ảnh chia sẻ)
  lang: 'vi',
  // Địa chỉ Cloudflare Worker đếm lượt xem + đánh giá (xem worker/README.md), không có "/" ở cuối.
  // Để trống '' thì web KHÔNG hiện lượt xem, đánh giá ở bất cứ đâu (không bao giờ hiện số giả).
  api: 'abacus', // lượt xem + chấm sao: 'abacus' (bộ đếm miễn phí, không cần tài khoản) hoặc địa chỉ Cloudflare Worker riêng (worker/README.md); '' = tắt
  // Trang nội bộ /admin/: nút "Sửa nội dung" mở Pages CMS (đăng nhập GitHub, sửa file trong repo)
  cms: 'https://app.pagescms.org',
};
export const NAV = [
  { id: 'home', href: '/', label: 'Trang chủ' },
  { id: 'kham-pha', href: '/truyen/', label: 'Khám phá' },
  { id: 'tu', href: '/tu-truyen/', label: 'Tủ truyện' },
];
// Trang phụ, hiện nhỏ ở cuối menu điện thoại và chân trang
export const NAV_SUB = [{ href: '/chinh-sach/', label: 'Chính sách & quyền riêng tư' }];
// Lựa chọn của bộ lọc ở trang Khám phá. Giá trị trong dữ liệu truyện (status, origin, age) nên lấy từ đây; giá trị lạ vẫn tự hiện thêm.
export const FILTERS = {
  status: ['Đang ra', 'Trọn bộ', 'Sắp ra'],
  origin: ['Việt Nam', 'Hàn Quốc', 'Trung Quốc', 'Nhật Bản'],
  age: ['Mọi lứa tuổi', '13+', '16+', '18+'],
};

// Mã bản dựng: ghi vào <html data-build> và /version.json; app.js so hai số này để báo "Có bản mới".
export const BUILD = Date.now().toString(36);
