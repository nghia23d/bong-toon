// Thông tin chung của web, sửa ở đây thì mọi trang tự cập nhật.
export const SITE = {
  name: 'Nghĩa Toon',
  slogan: 'Truyện tranh cuộn dọc, đọc một mạch.',
  description: 'Nghĩa Toon là web đọc truyện tranh cuộn dọc (webtoon) tiếng Việt: truyện gốc, đọc miễn phí, mượt trên điện thoại và máy tính.',
  url: 'https://nghia23d.github.io', // đổi thành tên miền thật khi có (canonical, sitemap, ảnh chia sẻ)
  lang: 'vi',
};
export const NAV = [
  { id: 'home', href: '/', label: 'Trang chủ' },
  { id: 'truyen', href: '/truyen/gio-nguoc/', label: 'Gió Ngược' },
  { id: 'tu', href: '/tu-truyen/', label: 'Tủ truyện' },
];
// Mã bản dựng: ghi vào <html data-build> và /version.json; app.js so hai số này để báo "Có bản mới".
export const BUILD = Date.now().toString(36);
