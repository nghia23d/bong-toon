// Thông tin hiển thị của một nhân vật, dùng chung cho thẻ nhân vật (trang chủ) và hồ sơ nhân vật (trang truyện).
import { asset } from '../data/index.js';
import { ACCENT } from '../config.mjs';
const cap = (t) => t.charAt(0).toUpperCase() + t.slice(1);
export const castInfo = (slug, c) => {
  const [aka, ...rest] = c.role.split(', ');
  return {
    aka, // "Tín sứ tuyến Bắc của Phong Tín Đường"
    age: rest.find((x) => /tuổi$/.test(x)) || '',
    // câu đầu của tính cách, tách theo dấu phẩy, giữ tối đa 3 ý ngắn làm chip
    tags: c.trait.split('.')[0].split(', ').map((t) => cap(t.trim())).filter((t) => t && t.length <= 26).slice(0, 3),
    acc: ACCENT[c.id] || '#D93A2F',
    cut: asset(`/truyen/${slug}/nv/${c.id}-cut.webp`), // ảnh tách nền (nếu đã có) để nhân vật "bước ra" khỏi khung
    pic: asset(`/truyen/${slug}/nv/${c.id}.webp`),
  };
};
