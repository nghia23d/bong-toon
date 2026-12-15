// Truyện "Gió Ngược": thông tin, nhân vật và kịch bản 10 chương (cổ trang huyền huyễn).
// Nhân vật chi tiết (ngoại hình để vẽ, giọng nói): characters/<id>/bible.json + voice.json. Ở đây là phần hiện trên web.

export const STORY = {
  slug: 'gio-nguoc',
  title: 'Gió Ngược',
  tagline: 'Gió chết. Một tín sứ. Một phong thư trễ mười năm.',
  short: 'Vân Đô sống bằng gió, cho tới ngày gió tắt. Tín sứ Vy nhặt được một phong thư niêm ấn không đề tên người nhận, và từ khắc đó bầy sói bão của Tháp Phong săn nàng.',
  long: [
    'Vân Đô dựng trên những đỉnh núi xuyên mây. Thư từ, hàng hóa, cả lửa đèn đều đi theo phong mạch, những dòng gió chảy giữa các đỉnh. Người cưỡi phong đao trên phong mạch để giao tin gọi là tín sứ.',
    'Ngày Vy, 22 tuổi, chạy chuyến đầu tiên dưới tên mình cũng là ngày phong mạch tắt. Trong ống thư của nàng có một linh thú gió trốn chạy và một phong thư mang con ấn đã mười năm không ai thấy.',
    'Muốn giao phong thư ấy, Vy phải lên tới tầng chín Tháp Phong, nơi kẻ giữ gió đã khóa cả bầu trời. Đi cùng nàng là một gã thợ cơ quan kiệm lời, một tín sứ số một không chịu đứng nhì, và bà chủ trà quán mang cái chân đồng cùng một món nợ cũ.',
  ],
  genres: ['Hành động', 'Cổ trang', 'Huyền huyễn'],
  age: '16+',
  status: 'Trọn bộ 10 chương',
  author: 'Nghĩa Toon',
  art: 'Tranh do AI vẽ theo kịch bản và bản mẫu nhân vật của Nghĩa Toon',
  published: '2026-12-15',
};

// want = điều nhân vật theo đuổi, fear = điều họ sợ hoặc che giấu, voice = cách ăn nói (để lời thoại mọi chương cùng một giọng)
export const CAST = [
  { id: 'vy', name: 'Vy', role: 'Tín sứ tuyến Bắc của Phong Tín Đường, 22 tuổi', look: 'Tóc đen buộc cao bằng dây đỏ, mắt hổ phách, sẹo mảnh cắt ngang chân mày trái. Áo giao lĩnh đỏ thẫm, bao tay da đen, nón lá tua đỏ đeo sau lưng, phong đao bạc bên hông.', trait: 'Lì, ít lời, nhận việc là làm tới cùng. Lớn lên ở tầng đáy Vân Đô, nơi gió không bao giờ xuống tới.', want: 'Chứng minh một đứa tầng đáy cũng mang nổi huy hiệu tín sứ.', fear: 'Bị bỏ lại. Nàng chưa từng nói ai đã bỏ nàng.', voice: 'Câu cụt, xưng “ta”. Không giải thích, không xin lỗi hai lần.' },
  { id: 'loc', name: 'Lốc', role: 'Linh thú gió trốn khỏi tháp', look: 'Cáo trắng nhỏ bằng con mèo, đuôi dài tan thành sương, mắt và vệt xoáy trên trán sáng xanh lơ.', trait: 'Không nói. Bám vai Vy như cái bóng. Khi nó sợ, trời nổi giông.', want: 'Không bao giờ quay lại ống thủy tinh.', fear: 'Tiếng khóa đồng.', voice: 'Im lặng. Mọi thứ nằm ở mắt và đuôi.' },
  { id: 'khoa', name: 'Khoa', role: 'Thợ cơ quan của Thiên Cơ Phường, 24 tuổi', look: 'Tóc búi thấp, khăn đen ngang trán, râu lún phún. Cánh tay trái xăm kín hình vẽ cơ quan, cánh tay phải bằng đồng từ khuỷu trở xuống.', trait: 'Điềm đạm, mỉa mai tỉnh rụi. Tin máy hơn tin người.', want: 'Làm ra một thứ bay được mà không cần xin phép gió.', fear: 'Cánh tay đồng nhắc hắn lần duy nhất hắn tin nhầm người.', voice: 'Nói chậm, khô, hay kết bằng một con số.' },
  { id: 'sam', name: 'Sấm', role: 'Tín sứ số một Phong Tín Đường, hiệu Lôi Điện, 25 tuổi', look: 'Tóc xanh đen xõa vai, một lọn trắng rủ bên mắt phải. Trường bào xanh than thêu chớp vàng, song đao chuôi vàng gác chéo sau lưng.', trait: 'Kiêu, thẳng, ghét về nhì. Chưa từng bỏ ai lại giữa đường, và ghét bị nhắc chuyện đó.', want: 'Giữ ngôi số một bằng thực lực, không bằng gia thế.', fear: 'Khi không còn gió, hắn chỉ là một kẻ chạy bộ.', voice: 'Mở đầu bằng “Hừ.” khi bị nói trúng. Gọi Vy là “tân binh”, tới chương 9 mới gọi “tín sứ”.' },
  { id: 'batu', name: 'Bà Tư', role: 'Chủ trà quán, cựu tín sứ, 68 tuổi', look: 'Tóc bạc tết một bím dài, sẹo mờ trên má trái, áo chàm tay xắn, tẩu đồng dài. Chân trái bằng đồng từ gối trở xuống.', trait: 'Pha trà chậm, nói chậm, nhìn thấu rất nhanh. Mười năm chưa lên đao lại.', want: 'Trả xong một món nợ trước khi quá muộn.', fear: 'Phải nhìn thẳng vào mắt người bà đã phụ.', voice: 'Xưng “lão nương”, gọi Vy là “nha đầu”. Gõ tẩu xuống bàn trước khi nói điều quan trọng.' },
  { id: 'tran', name: 'Trấn', role: 'Các chủ Phong Các, kẻ giữ gió, 58 tuổi', look: 'Cao gầy, mặt tái, ria rủ và chòm râu nhọn, mũ sa đen cao. Triều phục đen xám viền vàng cũ, trượng đen gắn chong chóng đồng.', trait: 'Lạnh, kiệm lời, chính xác như canh giờ. Mười năm nay sáng nào cũng xuống xem hòm thư.', want: 'Một lá thư.', fear: 'Rằng sẽ chẳng bao giờ có lá thư nào.', voice: 'Xưng “lão phu”. Câu cụt, không cao giọng, im một nhịp rồi mới đáp.' },
];

// Kịch bản từng chương: chapters/chXX/script.json (sinh từ story/kich-ban.mjs bằng tools/ve-anh/tao-script.mjs).
import { readdirSync, readFileSync } from 'node:fs';
export const CHAPTERS = readdirSync('chapters').filter((d) => /^ch\d\d$/.test(d)).sort().map((d) => JSON.parse(readFileSync(`chapters/${d}/script.json`, 'utf8')));
