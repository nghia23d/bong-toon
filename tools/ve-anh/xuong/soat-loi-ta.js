export const meta = { name: 'soat-loi-ta', description: 'Soát lời tả tranh trước khi máy vẽ, tìm chỗ sẽ ra sai', phases: [{ title: 'Soát' }] }
// args: {goc:'<gốc repo>', nhom:[[4,5],[6,7]]}
const A=typeof args==='string'?JSON.parse(args):args, GOC=A.goc
const S={type:'object',required:['sua'],properties:{sua:{type:'array',items:{type:'object',required:['k','loi','moi'],properties:{k:{type:'string',description:'khoá "chương:khung" y như trong ta-anh.json'},loi:{type:'string',description:'một câu: cái gì sẽ ra sai'},moi:{type:'string',description:'lời tả mới, nguyên câu, đủ để thay'}}}}}}
const NHOM=A.nhom
phase('Soát')
const r=await parallel(NHOM.map(ch=>()=>agent(`Bạn soát lời tả tranh tiếng Anh cho máy vẽ Anima, TRƯỚC khi vẽ, để đỡ phải vẽ lại. Chỉ đọc, không sửa tệp nào.
1. Đọc ${GOC}/docs/quy-trinh/3b-anime-may-mac.md, kỹ nhất là mục "Soát và viết lại lời tả" (các điều 1 đến 20).
2. Chạy: python3 -c "import json;t=json.load(open('${GOC}/truyen/chay-truoc-bien/ta-anh.json'));[print(k,'=>',v,'\\n') for k,v in t.items() if int(k.split(':')[0]) in ${JSON.stringify(ch)}]"
3. Đọc kịch bản từng chương: ${ch.map(c=>`${GOC}/.may-ve/ve-lai/kich-ban/ch${String(c).padStart(2,'0')}.json`).join(' và ')} (panels: image, dialogue, sfx, và lời tả cảnh nếu có) để biết khung đó phải kể chuyện gì. Tóm tắt truyện: ${GOC}/truyen/chay-truoc-bien/story/da-ke.json. Nhân vật: ${GOC}/truyen/chay-truoc-bien/characters/*/bible.json (mục "anime" là chữ sẽ thay vào {tên}).
4. Với TỪNG khung tự hỏi: (a) phạm điều nào trong 20 điều; (b) tranh vẽ đúng lời tả thì người đọc lạ có hiểu đúng thoại của khung đó không; ai đang nói có trong tranh và đang há miệng hay làm đúng việc đó không; (c) hai khung liền nhau cùng cảnh có tả áo quần, nơi chốn, thời tiết, đồ cầm tay khớp nhau không; (d) số người trong thẻ đầu có khớp số người được tả không.
Chỉ trả về khung có lỗi THẬT, chắc là sẽ ra sai. Khung ổn thì bỏ qua, đừng viết lại cho hay hơn. Lời tả mới giữ nguyên cấu trúc, giữ các chỗ trống {hen-lon}, {tep}…, chỉ sửa chỗ sai, tối đa khoảng 130 từ. Thứ máy không vẽ được (chữ X, chữ viết) thì chừa chỗ trống như điều 11. Nhân vật mặc kín đáo, người lớn ra người lớn, trẻ con ra trẻ con.`,{label:`ch ${ch.join(', ')}`,model:'sonnet',schema:S,phase:'Soát'})))
return r.map((x,i)=>({ch:NHOM[i],sua:x?x.sua:null}))
