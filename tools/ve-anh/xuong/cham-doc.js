export const meta = { name: 'cham-ctb', description: 'Người lạ đọc và giám khảo tranh chấm các chương Dấu Giày Dưới Đáy Biển', phases: [{ title: 'Chấm' }] }
// args: {goc:'<thư mục repo tuyệt đối>', ch:[2,3], doc:2, tranh:1}
const a = args, D = a.goc + '/tools/ve-anh/out/', V = []
for (const n of a.ch) { const c = (a.truyen || 'chay-truoc-bien') + '-ch' + String(n).padStart(2, '0')
  for (let i = 0; i < (a.doc ?? 1); i++) V.push([n, 'đọc', `${D}doc/${c}/lenh.txt`, i])
  for (let i = 0; i < (a.tranh ?? 1); i++) V.push([n, 'tranh', `${D}cham/${c}/lenh.txt`, i]) }
return await parallel(V.map(([n, k, f, i]) => () => agent(`Đọc ${f} và làm đúng từng bước. Không sửa file nào.`, { label: `ch${n} ${k} ${i + 1}`, phase: 'Chấm', model: 'sonnet' }).then((t) => ({ n, k, t }))))
