// /tim.json: danh sách truyện gọn cho ô tìm nhanh ở header (search.js) và cho Worker kiểm slug / số chương (worker/index.js).
import { STORIES, storyUrl, haystack } from '../data/index.js';
export const GET = () => new Response(JSON.stringify(STORIES.map((s) => ({ slug: s.slug, title: s.title, url: storyUrl(s.slug), cover: s.coverSm, genres: s.genres, status: s.status, chapters: s.chapters.length, find: haystack(s) }))), { headers: { 'Content-Type': 'application/json' } });
