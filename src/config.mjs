// Thông tin chung của web, sửa ở đây thì mọi trang tự cập nhật.
export const SITE = {
  name: 'Nghĩa Toon',
  slogan: 'Một chương nữa thôi… rồi ngủ.',
  lead: 'Truyện tranh cuộn dọc tiếng Việt, đọc miễn phí.',
  description: 'Nghĩa Toon là web đọc truyện tranh cuộn dọc (webtoon) tiếng Việt: truyện gốc, đọc miễn phí, mượt trên điện thoại và máy tính.',
  url: 'https://nghia23d.github.io', // đổi thành tên miền thật khi có (canonical, sitemap, ảnh chia sẻ)
  lang: 'vi',
};
export const NAV = [
  { id: 'home', href: '/', label: 'Trang chủ' },
  { id: 'truyen', href: '/truyen/gio-nguoc/', label: 'Gió Ngược' },
  { id: 'tu', href: '/tu-truyen/', label: 'Tủ truyện' },
];
// Trang phụ, hiện nhỏ ở cuối menu điện thoại và chân trang
export const NAV_SUB = [{ href: '/chinh-sach/', label: 'Chính sách & quyền riêng tư' }];
// Màu riêng của nhân vật, theo từng truyện; chỉ dùng trong trang của truyện đó (hồ sơ nhân vật), không dùng cho khung web chung.
// shortcut: nên chuyển vào dữ liệu truyện (CAST[i].color) khi sửa src/data.
export const CAST_COLOR = { 'gio-nguoc': { vy: '#C8283A', sam: '#2B3A8C', khoa: '#B07A3A', batu: '#3F3A78', tran: '#4A4E57', loc: '#39D0E0' } };

// Mã bản dựng: ghi vào <html data-build> và /version.json; app.js so hai số này để báo "Có bản mới".
export const BUILD = Date.now().toString(36);
