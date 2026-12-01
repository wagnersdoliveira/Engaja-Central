const fs = require('fs');
const path = require('path');

const dbPath = path.join(__dirname, '..', 'data', 'posts.json');

function getPosts() {
  if (!fs.existsSync(dbPath)) return [];
  return JSON.parse(fs.readFileSync(dbPath, 'utf8') || '[]');
}

function savePost(post) {
  const posts = getPosts();
  const p = { id: Date.now(), criadoEm: new Date().toISOString(), ...post };
  posts.push(p);
  fs.writeFileSync(dbPath, JSON.stringify(posts, null, 2));
  return p;
}

module.exports = { getPosts, savePost };