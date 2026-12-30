export const meta = { name: 'soat-anh-ctb', description: 'Soát tranh mới Dấu Giày Dưới Đáy Biển từng chương, viết lại lời tả khung hỏng, đặt bong bóng', phases: [{ title: 'Soát' }] }
const Q = { type: 'object', required: ['da_xem', 've_lai', 'bong', 'nhan_xet'], properties: {
  da_xem: { type: 'integer', description: 'số thẻ đã đọc' },
  ve_lai: { type: 'array', items: { type: 'object', required: ['khung', 'loi', 'ta_moi', 'nang'], properties: { khung: { type: 'string' }, loi: { type: 'string', description: 'một câu tiếng Việt' }, nang: { type: 'integer', description: '3 = sai chuyện hoặc hỏng nặng, 2 = thấy ngay, 1 = nên sửa' }, ta_moi: { type: 'string', description: 'lời tả mới tiếng Anh, hoặc rỗng' } } } },
  chon: { type: 'array', description: 'khung có nhiều hạt: hạt đẹp nhất', items: { type: 'object', required: ['khung', 'hat'], properties: { khung: { type: 'string' }, hat: { type: 'string' } } } },
  bong: { type: 'array', items: { type: 'string' } }, nhan_xet: { type: 'string' } } }
// args: {goc:'<thư mục repo tuyệt đối>', ch:[{n:3, chi?:'thẻ nào', them?:'dặn thêm'}]}
const R = args.goc, A = args.ch, TR = args.truyen || 'chay-truoc-bien'
const r = await parallel(A.map((a) => () => agent(`Đọc ${R}/docs/quy-trinh/3b-anime-may-mac.md (mục Soát và viết lại lời tả) rồi làm đúng từng bước cho CHƯƠNG ${a.n}. Thẻ nằm ở ${R}/.may-ve/ve-lai/the/ch${String(a.n).padStart(2, '0')}/${a.chi ? ` — chỉ các thẻ: ${a.chi}` : ` (tất cả tệp .jpg, theo thứ tự số)`}. Lời tả ở ${R}/truyen/${TR}/ta-anh.json. ${a.them || ''} Không sửa file nào, chỉ trả kết quả.`, { label: `chương ${a.n}`, phase: 'Soát', schema: Q }).then((k) => ({ n: a.n, ...k }))))
return r.filter(Boolean)
