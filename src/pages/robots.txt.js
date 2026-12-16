// robots.txt: cho Google/Bing index bình thường; chặn bot thu thập để HUẤN LUYỆN AI hoặc sao chép (danh sách giống web Nghĩa PT),
// cho bot TÌM KIẾM của AI (OAI-SearchBot, ChatGPT-User, Claude-SearchBot, Claude-User, PerplexityBot) đọc để truyện được giới thiệu. Google Hình ảnh: chỉ chặn tranh trong chương, vẫn cho lấy bìa và ảnh nhân vật (để còn lên Google Hình ảnh).
// Lưu ý: bot chỉ đọc robots.txt ở gốc tên miền; khi web còn ở nghia23d.github.io/bong-toon/ thì file này chưa có hiệu lực (thẻ meta noai trong Base.astro vẫn có).
const AI_BOTS = ['GPTBot', 'ClaudeBot', 'Claude-Web', 'anthropic-ai', 'Google-Extended', 'CCBot', 'Bytespider', 'Amazonbot', 'Applebot-Extended', 'meta-externalagent', 'FacebookBot', 'cohere-ai', 'cohere-training-data-crawler', 'Diffbot', 'ImagesiftBot', 'Omgilibot', 'YouBot', 'Timpibot', 'img2dataset'];
export const GET = ({ site }) => {
  const B = import.meta.env.BASE_URL.replace(/\/$/, '');
  const body = [...AI_BOTS.map((b) => `User-agent: ${b}\nDisallow: /\n`), `User-agent: Googlebot-Image\nAllow: ${B}/truyen/*/bia.webp\nAllow: ${B}/truyen/*/nv/\nDisallow: ${B}/truyen/\n`, `User-agent: *\nAllow: /\nDisallow: ${B}/admin/\n`, `Sitemap: ${new URL(B + '/sitemap-index.xml', site)}`].join('\n');
  return new Response(body + '\n');
};
