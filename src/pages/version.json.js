// /version.json: mã bản dựng hiện tại, để trang đang mở biết đã có bản mới (xem app.js).
import { BUILD } from '../config.mjs';
export const GET = () => new Response(JSON.stringify({ v: BUILD }), { headers: { 'Content-Type': 'application/json' } });
