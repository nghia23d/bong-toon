// Thông tin hiển thị của một nhân vật: hồ sơ nhân vật (trang truyện). Màu riêng = cast[].color trong src/data/<slug>.json.
import { asset } from '../data/index.js';
export const castInfo = (slug, c) => {
  const [aka, ...rest] = c.role.split(', ');
  return {
    aka, // "Tín sứ tuyến Bắc của Phong Tín Đường"
    age: rest.find((x) => /tuổi$/.test(x)) || '',
    tags: c.tags || [],
    acc: c.color || '#5C6285',
    cut: asset(`/truyen/${slug}/nv/${c.id}-cut.webp`), // ảnh tách nền (nếu đã có) để nhân vật "bước ra" khỏi khung
    pic: asset(`/truyen/${slug}/nv/${c.id}.webp`),
  };
};
