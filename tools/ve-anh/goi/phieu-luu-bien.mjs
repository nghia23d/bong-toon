// Gói phiêu lưu biển: bản máy đọc của docs/the-loai/phieu-luu-bien.md mục 4–6. Sửa ở đây thì sửa cả file md.
// Bản 24/12/2026: nhân vật đẹp, nét mảnh, tô mềm. Vẽ bằng Anima trên máy Mac (tools/ve-anh/tao-prompt-anime.mjs); câu nét vẽ gửi cho Anima là DAU trong file đó (đổi riêng cho một truyện: "anime.dau" trong world.json), bản dưới đây dành cho Codex hoặc klein.
export const ROLE = 'an original Vietnamese island sea-adventure webtoon';
export const STYLE = 'Original Vietnamese island sea-adventure webtoon, full color 2D illustration for phone reading. Delicate tapered lineart in deep ink blue-brown, slightly firmer outer contour, very light lines on nose and lips. Clean cel shading in two soft tones, warm golden lantern light on the faces and a cool turquoise sea-glow rim light on hair and shoulders; skin stays warm and fresh, never grey or green. Expressive eyes: defined upper lash line, layered iris, one clear catchlight, visible upper eyelid. Hair in large flowing locks moving in the sea wind, fine loose strands, one soft sheen band. Attractive people with natural heroic proportions, about seven and a half heads tall, each with a clearly different face shape, eyes, nose, hair and build. Practical beautiful costumes of linen, leather, rope and brass with believable folds. Painterly simplified backgrounds with depth: luminous turquoise night, wet sand reflections, sea mist, golden lantern points. Dynamic camera, clear silhouettes, matte finish.';
export const MOOD = {
  A: 'Luminous deep teal night with one warm golden lantern as the key light, turquoise rim light, strong clear silhouettes.',
  B: 'Brighter clean colours, lively comic expression, simple background with a few speed lines.',
  C: 'Warm golden indoor lamp light, soft amber and brown, quiet.',
  D: 'Wide shot, tiny figures, huge open seabed with wet reflections, turquoise sky, scattered golden lantern dots.',
  E: 'Faded sepia and pale blue memory, thin lines, soft vignette.',
};
export const AVOID = 'Avoid: any text, letters, numbers, watermark, photorealism, 3D render look, plastic skin, flat black hair masses, permanent frown, muddy green or grey faces, thick uniform black outlines, big-headed proportions, cluttered background, extra limbs, gore, nudity.';
export const MAU = null;
