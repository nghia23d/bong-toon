# 2b. Stylist: mỗi truyện một gu, mỗi nhân vật một ý

Làm TRƯỚC khi viết lời tả tranh. Chủ web yêu cầu (28/12/2026): nhìn một khung là biết truyện nào, không truyện nào giống nét, giống màu, giống dáng nhân vật với truyện khác.

## Gu của từng truyện

| Truyện | Nét | Ba màu | Dáng chung |
| --- | --- | --- | --- |
| Dấu Giày Dưới Đáy Biển | gọn, tô phẳng, nhiều đêm | kem, cam đất, xanh đêm biển | áo rộng, ủng, khăn quàng bay |
| Kẻ Mượn Bóng | viền đậm, tô mảng phẳng | đỏ son, mực đen, vàng nắng chiều | áo khoác mở, quấn chân, tóc xù |
| Đừng Hứa Với Sói | mực mảnh, bóng xám loãng, nền gần như không màu (thẻ `spot color`) | xám tuyết, đỏ sẫm, vàng bùa | lông thú, chần bông, nhiều lớp, thắt dây |
| Hải Tặc Đi Xin | viền đen dày sạch, màu phẳng, mây trắng to (đã chốt) | xanh ngọc, san hô, tím nhạt | vải vá, tay xắn, chân đất, đồ quá khổ |
| Tiệm Mất Gì Cũng Tìm (bạn có món đồ lạ) | sách tranh, nét tròn đều, viền nâu | kem, bạc hà, vàng bơ | học sinh, đầu tròn, đồ đơn giản |
| Thiên Hạ Đệ Nhất Té | mực đậm nhạt, viền đen, nền trống một màu (đã chốt) | cam đất, xanh lục, trời vàng | đồ tập vá, cuộn chiếu, giày vải; mỗi người một khối: cuộn, vuông, cột, tròn |
| Trứng Không Chịu Nở (thú đồng hành) | màu nước thật, mép loang, chừa giấy trắng | xanh trời, xanh cỏ, trắng vỏ trứng, một chấm đỏ | đồ lao động nông trại, áo nhồi trấu dày, thú tròn |
| Hát Trúng Tim Đen (hô bài) | mảnh, bay, nhiều dải giấy lụa | hồng sen, tím đêm, vàng đèn lồng | áo giấy trắng dài, hình lá bài hiện dần lên áo |

Mọi nhân vật chính da trắng sáng (`pale fair skin` trong bible): chủ web chê da nâu. Vẽ thử thấy da sậm thì sửa bible, đừng đợi vẽ xong cả chương.

Truyện mới thêm một dòng ở đây trước khi vẽ. Trùng hai trong ba cột với truyện cũ thì đổi.

## Từng nhân vật, theo thứ tự

1. **Một ý về con người đó**, viết một câu. Ví dụ: "cái gì cũng một bên", "đứa hay giấu đồ", "quyển sổ biết đi".
2. **Dáng đen**: tô đen cả người vẫn nhận ra ai. Khác nhau ở nón, vai áo, độ rộng tay áo, chiều dài tóc. Trong một truyện không hai người cùng dáng.
3. **Chất vải**: lông, chần bông, lanh, da. Chất vải nói được nơi họ sống và họ giàu hay nghèo.
4. **Màu**: một màu chính của người đó, lấy trong ba màu của truyện, thêm một màu phụ. Màu nhấn của truyện chỉ cho một người.
5. **Một món nhận diện** (khăn, nón, dây bùa, sợi khuyên). Đúng một món.
6. **Đồ kể chuyện**: món đó phải đổi khi nhân vật đổi (cho đi, rách, trả lại).
7. Viết bằng chữ máy vẽ hiểu, mỗi món 3 tới 6 chữ tiếng Anh, tối đa 5 món. Để vào `bible.json → anime.do`, thêm `y_do` ghi ý ở mục 1.
8. So với nam chính, nữ chính của các truyện đang có: khác kiểu tóc, khác kiểu cười lúc đứng yên, khác áo ngoài.

## Thử

Bốn kiểu nét × hai nhân vật chính, cả người, cùng một cảnh nền, cùng hạt giống. Xếp cạnh một khung của truyện gần nhất. Thẻ nhẹ (watercolor, storybook) gần như không đổi được nét; thẻ đổi hẳn là `spot color`, `limited palette`, `traditional media`, `thick outlines`. Chọn kiểu đẹp và khác nhất, chép vào `world.json → anime.dau/dem/trong`, gửi chủ web xem.

## Học gì từ bộ truyện gợi cảm hứng (tra mạng 28/12/2026)

Trước khi thiết kế, tra xem bộ đó dựng nhân vật bằng cách nào. Lấy **cách làm**, không lấy hình: không trùng kiểu tóc, màu áo, món đồ nhận diện của nhân vật gốc.

| Bộ | Cách họ làm | Mình làm |
| --- | --- | --- |
| InuYasha | Một mảng màu đơn đặt lên cả bộ áo; bộ áo là đồ cha để lại nên tự nó kể chuyện; nét thú nằm ở thói quen (chân trần, ngồi chồm hổm, đánh hơi) chứ không chỉ ở tai | Đừng Hứa Với Sói: màu nhấn là khăn đỏ mẹ đan, cho đi rồi được trả lại; Rưỡi hay đánh hơi, ngồi chồm hổm, tai cụp tai vểnh theo tâm trạng. Tránh: áo đỏ, tóc trắng dài xoã, chân trần |
| One Piece | Tô đen vẫn nhận ra, nhờ một món đồ và tỉ lệ người phóng đại, mỗi người một cỡ | Hải Tặc Đi Xin: thuyền trưởng thấp mà áo quá khổ, thợ may cao gầy như cây kim, đầu bếp vuông như cái tủ. Tránh: nón rơm, áo ba lỗ đỏ, ba thanh kiếm |
| Dragon Ball (thời đầu) | Nét viền rõ, ít đổ bóng, khối hình đơn giản, hình con mắt nói tính người | Truyện săn báu vật: nét rõ, một lớp bóng, bụi và trời rộng; phân biệt người bằng hình con mắt và dáng đứng. Tránh: đồ tập cam, tóc chĩa nhọn, đuôi khỉ |
| Doraemon | Vòng tròn và bầu dục, nhìn hình bé xíu vẫn ra, trẻ con vẽ lại được; mỗi đứa một kiểu đầu | Tiệm Mất Gì Cũng Tìm: mỗi nhân vật dựng từ một hình (tròn, vuông, tam giác), một màu áo cố định. Tránh: xanh dương trắng, chuông cổ, mèo máy |
| Pokemon | Tô đen vẫn phân biệt được từng con; con nào ngầu quá thì bớt đi, thêm một nét vụng cho cân; tranh giới thiệu vẽ màu nước | Trứng Không Chịu Nở: mỗi con thú một hình khối và một tật vụng về. Tránh: bóng bắt thú, chuột điện, huy hiệu, nón đỏ trắng |
| Cardcaptor Sakura | Mỗi lần ra trận một bộ đồ mới, vì mặc hoài một bộ thì buồn; nét đơn giản, trẻ | Hát Trúng Tim Đen: một chiếc áo giấy trắng, mỗi lá bài về thì áo thêm hình. Tránh: gậy phép, thú gác có cánh, vòng tròn phép |

Nguồn đã đọc: [Wikipedia, InuYasha](https://www.wikipedia.org/wiki/Inuyasha), [The Filibuster, One Piece](https://thefilibusterblog.com/the-unconventional-character-designs-of-one-piece-explained/), [The Dao of Dragon Ball](https://thedaoofdragonball.com/questions-answers/why-is-dragon-ball-so-beautiful), [Made Good Designs, Fujiko F. Fujio](https://madegooddesigns.com/fujiko-f-fujio/), [Siliconera, Sugimori](https://www.siliconera.com/2018/07/27/pokmon-designer-on-balancing-cool-or-cute-pokmon-by-adding-uncool-or-uncute-features/), [Smogon, Pokemon Art](https://www.smogon.com/articles/pokemon-art-through-ages), [Wikipedia, Cardcaptor Sakura](https://www.wikipedia.org/wiki/Cardcaptor), [Nhân Dân, hội bài chòi](https://nhandan.vn/ocop/hoi-choi-doc-dao-ngay-xuan-post194906.html). Phần "mình làm" là quyết định riêng, không phải lời của nguồn.
