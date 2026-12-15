-- Bảng của Worker lượt xem / đánh giá (chạy một lần: xem README.md)
CREATE TABLE IF NOT EXISTS views (slug TEXT NOT NULL, ch INTEGER NOT NULL DEFAULT 0, n INTEGER NOT NULL DEFAULT 0, PRIMARY KEY (slug, ch)); -- ch = 0: cả truyện
CREATE TABLE IF NOT EXISTS seen (k TEXT PRIMARY KEY, day INTEGER NOT NULL); -- dấu "người này đã xem hôm nay", xóa sau 2 ngày
CREATE INDEX IF NOT EXISTS seen_day ON seen (day);
CREATE TABLE IF NOT EXISTS rates (slug TEXT NOT NULL, who TEXT NOT NULL, stars INTEGER NOT NULL CHECK (stars BETWEEN 1 AND 5), at INTEGER NOT NULL, PRIMARY KEY (slug, who));
