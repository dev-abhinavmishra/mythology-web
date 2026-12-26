// ES5 syntax check: parse each file with acorn in strict ES5 mode (ecmaVersion 5).
// Usage: node es5check.js file1.js [file2.js ...]
// Exits 0 if all files parse as ES5, 1 otherwise.
const fs = require('fs');
const path = require('path');
const acorn = require('./acorn.js');

let bad = 0;
for (const file of process.argv.slice(2)) {
  const name = path.basename(file);
  try {
    acorn.parse(fs.readFileSync(file, 'utf8'), { ecmaVersion: 5, sourceType: 'script' });
    console.log(name + ': ES5 OK');
  } catch (e) {
    bad++;
    console.log(name + ': ES5 FAIL - ' + e.message);
  }
}
process.exit(bad ? 1 : 0);
