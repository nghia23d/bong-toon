// Truyện "Gió Ngược": thông tin, nhân vật và kịch bản 10 chương (cổ trang huyền huyễn).
// Nhân vật chi tiết (ngoại hình để vẽ, giọng nói): characters/<id>/bible.json + voice.json. Ở đây là phần hiện trên web.

export const STORY = {
  slug: 'gio-nguoc',
  title: 'Gió Ngược',
  tagline: 'Gió chết. Một tín sứ. Một phong thư trễ mười năm.',
  short: 'Vân Đô sống bằng gió, cho tới ngày gió tắt. Tín sứ Vy nhặt được một phong thư đóng dấu sáp, không đề tên người nhận, và từ khắc đó bầy sói bão của Tháp Phong săn nàng.',
  long: [
    'Vân Đô dựng trên những đỉnh núi xuyên mây. Thư từ, hàng hóa, cả lửa đèn đều đi theo những dòng gió chảy giữa các đỉnh. Người cưỡi đao trên dòng gió để giao tin gọi là tín sứ.',
    'Ngày Vy, 22 tuổi, chạy chuyến đầu tiên dưới tên mình cũng là ngày gió tắt. Trong ống thư của nàng có một linh thú gió trốn chạy và một phong thư mang dấu sáp đã mười năm không ai thấy.',
    'Muốn giao phong thư ấy, Vy phải lên tới tầng chín Tháp Phong, nơi kẻ giữ gió đã khóa cả bầu trời. Đi cùng nàng là một gã thợ máy kiệm lời, một tín sứ hạng nhất không chịu đứng nhì, và bà chủ trà quán mang cái chân đồng cùng một món nợ cũ.',
  ],
  genres: ['Hành động', 'Cổ trang', 'Huyền huyễn'],
  age: '16+',
  status: 'Trọn bộ 10 chương',
  author: 'Nghĩa Toon',
  art: 'Tranh do AI vẽ theo kịch bản và bản mẫu nhân vật của Nghĩa Toon',
  published: '2026-12-15',
};

// Hồ sơ hiện trên web (4 mục). Ngoại hình phải khớp characters/<id>/bible.json; giọng khớp voice.json.
// tags = 2–3 nét tính cách ngắn làm chip · look = Ngoại hình · about = Con người (tính cách, muốn gì, sợ gì) · story = Trong truyện (không tiết lộ kết) · voice = Cách nói
export const CAST = [
  { id: 'vy', name: 'Vy', role: 'Tín sứ tập sự tuyến Bắc, 22 tuổi', tags: ['Lì', 'Ít lời', 'Nhận là làm tới cùng'],
    look: 'Dáng gọn, rắn rỏi. Tóc đen dài buộc đuôi ngựa cao bằng dây đỏ, vài sợi xõa ngang mặt. Mắt hổ phách hẹp và sắc, một vết sẹo mảnh cắt ngang chân mày trái. Áo giao lĩnh đỏ thẫm cổ đen, thêu phẳng hình cánh chim nhỏ trên ngực trái, đai đen bản rộng, bao tay da đen. Bên hông phải là ống thư da sẫm, bên người là thanh đao bạc mỏng buộc tua đỏ.',
    about: 'Lớn lên ở tầng đáy Vân Đô, nơi gió không thổi tới, nên Vy quen chạy bằng chân từ bé. Nàng lì, ít lời, đã nhận việc thì làm tới cùng, kể cả khi chẳng ai tin nàng làm nổi. Điều nàng muốn là chứng minh một đứa tầng đáy cũng đeo được huy hiệu tín sứ. Điều nàng sợ là bị bỏ lại, và nàng chưa từng kể ai đã bỏ mình.',
    story: 'Ngày Vy chạy chuyến thử đầu tiên cũng là ngày gió cả thành tắt. Trong ống thư của nàng có thêm một con cáo gió lạ và một lá thư không đề tên người nhận. Luật tín sứ là thư đã nhận thì phải tới tay người nhận, nên Vy quyết lên tận tầng chín Tháp Phong.',
    voice: 'Câu cụt, ba tới tám chữ. Xưng “ta”, gọi người khác là “ngươi”, với người lớn tuổi thì “bà”, “ông”. Không giải thích, không xin lỗi hai lần, hay đáp bằng một câu khẳng định thay vì trả lời câu hỏi. Câu cửa miệng: “Thư đã nhận là thư phải tới.”' },
  { id: 'loc', name: 'Lốc', role: 'Cáo gió trốn khỏi Tháp Phong', tags: ['Không nói', 'Bám người', 'Sợ thì trời nổi giông'],
    look: 'Một con cáo trắng thon, chỉ to bằng con mèo, nhẹ như không. Đuôi rất dài, phần cuối tan thành sương trắng trong suốt. Mắt hẹp sáng xanh lơ, trên trán và hai bên sườn có những đường xoáy cùng màu. Đẹp nhưng lạnh, không phải kiểu dễ thương.',
    about: 'Lốc không nói, mọi cảm xúc nằm ở mắt và cái đuôi. Nó bám vai Vy như một cái bóng, tham ăn, hay gặm tem thư. Khi nó hoảng, mây giông kéo tới. Điều nó muốn là không bao giờ bị nhốt lại. Điều nó sợ là tiếng khóa đồng.',
    story: 'Lốc chui ra từ ống thư của Vy đúng ngày gió tắt. Sói bão của Tháp Phong săn nó từ mái nhà tới tận phố, và cả nhóm dần nhận ra con cáo này mang trong người một mảnh gió.',
    voice: 'Không có lời. Tai cụp là sợ, đuôi quấn cổ tay Vy là tin, mắt sáng xanh là gió đang ở gần.' },
  { id: 'khoa', name: 'Khoa', role: 'Thợ máy ở xưởng dưới mái nhà, 24 tuổi', tags: ['Điềm đạm', 'Mỉa mai tỉnh rụi', 'Tin máy hơn tin người'],
    look: 'Người gầy mà rắn, râu lún phún. Tóc đen rối búi thấp, buộc khăn đen ngang trán, mắt khép hờ lúc nào cũng như buồn ngủ. Áo không tay màu than, tạp dề da nâu in hình bánh răng. Cả cánh tay trái xăm kín bản vẽ máy móc. Cẳng tay phải bằng đồng, cổ tay lộ bánh răng.',
    about: 'Khoa nói chậm, khô, và hay chốt bằng một con số. Hắn điềm đạm tới mức người ta tưởng hắn chẳng quan tâm, cho tới khi hắn thức trắng sửa một cái máy lần thứ mười. Điều hắn muốn là làm ra thứ bay được mà không cần xin phép gió. Cánh tay đồng nhắc hắn lần duy nhất hắn tin nhầm người.',
    story: 'Mái xưởng của Khoa bị Vy và Sấm rơi trúng lần thứ hai trong tuần. Cây kim chỉ gió của hắn là thứ đầu tiên cho thấy gió không tắt mà đang bị nhốt trên tháp. Để lên tới đó, hắn dựng Mộc Điểu, chiếc máy bay gỗ chạy bằng bánh đà.',
    voice: 'Xưng “ta”, gọi Vy và Sấm là “ngươi”, gọi Sấm là “hạng nhất” khi trêu. Câu ngắn, giọng đều, đùa mà mặt không đổi. Hay nói bằng con số: “Mười hai lượng.”, “Hỏng chín phần mười.”' },
  { id: 'sam', name: 'Sấm', role: 'Tín sứ hạng nhất, hiệu Lôi Điện, 25 tuổi', tags: ['Kiêu', 'Thẳng', 'Ghét về nhì'],
    look: 'Cao, vai rộng. Tóc xanh than dài xõa vai, một lọn trắng rủ xuống bên phải mặt. Mắt hẹp, ánh nhìn ngạo, khóe miệng hay nhếch. Trường bào xanh than dài ngoài áo đen bó, chỉ cổ áo in hình tia chớp vàng, găng tay đen. Hai thanh đao ngắn chuôi vàng gác chéo sau lưng.',
    about: 'Sấm kiêu và thẳng, ghét về nhì hơn ghét thua. Hắn chưa từng bỏ ai lại giữa đường, và ghét bị nhắc chuyện đó. Điều hắn muốn là giữ ngôi hạng nhất bằng thực lực, không nhờ gia thế. Điều hắn sợ là khi không còn gió, hạng nhất cũng chỉ là một kẻ chạy bộ.',
    story: 'Sấm giật lá thư khỏi tay Vy vì cho rằng thư lên tháp phải để hạng nhất lo. Khi sói bão kéo xuống phố, hai người buộc phải đánh chung, và từ đó hắn đi cùng nhóm, miệng thì vẫn chê “tân binh”.',
    voice: 'Mở đầu bằng “Hừ.” khi bị nói trúng. Xưng “ta”, gọi Vy là “tân binh”, gọi Khoa là “thợ”. Câu ngắn, mỉa, hay đặt câu hỏi tu từ: “Hết gió mà cũng đuổi kịp?”' },
  { id: 'batu', name: 'Bà Tư', role: 'Chủ trà quán, cựu tín sứ, 68 tuổi', tags: ['Chậm rãi', 'Nhìn thấu', 'Mang một món nợ cũ'],
    look: 'Dáng thẳng, đầy tự trọng. Tóc bạc tết một bím dày vắt qua vai, mắt sâu và sắc, mặt nhiều nếp nhăn, má trái có vết sẹo mờ. Áo giao lĩnh chàm sẫm xắn tay, đai đen. Lúc nào cũng cầm tẩu đồng dài mảnh. Chân trái từ gối trở xuống bằng đồng.',
    about: 'Bà pha trà chậm, nói chậm, nhưng nhìn thấu người rất nhanh. Mười năm nay bà chưa cầm đao lại lần nào. Điều bà muốn là trả xong một món nợ trước khi quá muộn. Điều bà sợ là phải nhìn thẳng vào mắt người mình đã phụ.',
    story: 'Dấu sáp trên lá thư dẫn Vy tới trà quán của Bà Tư. Bà nhận ra lá thư ngay, vì mười năm trước chính chuyến đưa nó đã lấy đi một chân của bà. Bà biết người nhận là ai, nhưng chưa đủ can đảm tự mình mang tới.',
    voice: 'Xưng “lão nương”, gọi Vy là “nha đầu”. Câu vừa phải, giọng đanh mà ấm. Gõ tẩu xuống bàn trước khi nói điều quan trọng.' },
  { id: 'tran', name: 'Lão Trấn', role: 'Người giữ gió ở tầng chín Tháp Phong, 58 tuổi', tags: ['Lạnh', 'Kiệm lời', 'Chính xác như canh giờ'],
    look: 'Cao, gầy, má hóp, mặt tái và nghiêm. Mắt xám hẹp, quầng thâm sâu. Ria dài rủ và chòm râu nhọn đen pha xám, tóc xám búi chặt dưới mũ sa đen cao. Áo đen và xám tro nhiều lớp, tay áo rất rộng. Tay cầm trượng đen gắn chong chóng đồng, bên đai đeo một chùm chìa khóa đồng nặng.',
    about: 'Lão lạnh, kiệm lời, chính xác như canh giờ. Mười năm nay, sáng nào lão cũng ra xem hòm thư, và sáng nào hòm thư cũng trống. Điều lão muốn chỉ là một lá thư. Điều lão sợ là sẽ chẳng bao giờ có lá thư nào.',
    story: 'Lão Trấn chỉ huy đàn sói bão canh tháp và giữ chìa khóa của mọi dòng gió. Lá thư không tên trong ống của Vy là gửi cho lão. Nhưng lão đã thôi tin vào thư từ từ lâu.',
    voice: 'Xưng “lão phu”. Câu cụt, không bao giờ cao giọng, im một nhịp rồi mới đáp: “Tháp Phong không tiếp khách. Lui.”' },
];

// Kịch bản từng chương: chapters/chXX/script.json (sinh từ story/kich-ban.mjs bằng tools/ve-anh/tao-script.mjs).
import { readdirSync, readFileSync } from 'node:fs';
export const CHAPTERS = readdirSync('chapters').filter((d) => /^ch\d\d$/.test(d)).sort().map((d) => JSON.parse(readFileSync(`chapters/${d}/script.json`, 'utf8')));
