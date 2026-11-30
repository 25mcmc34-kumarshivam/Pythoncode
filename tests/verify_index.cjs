// Exercise the offline index script with a minimal DOM and browser storage.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');

const root = path.resolve(__dirname, '..');
const html = fs.readFileSync(path.join(root, 'index.html'), 'utf8');
const [, payload, script] = html.match(
  /<script type="application\/json" id="data">([\s\S]*?)<\/script>\s*<script>([\s\S]*?)<\/script>/
);
const entries = JSON.parse(payload);
assert.ok(entries.length > 250);
assert.equal(new Set(entries.map(entry => entry.path)).size, entries.length);
for (const entry of entries) {
  assert.ok(fs.existsSync(path.join(root, entry.path)), entry.path);
  assert.ok(entry.source.length > 0, entry.path);
  assert.ok(entry.output.length > 0, entry.path);
}

class Element {
  constructor() {
    this.childNodes = [];
    this.events = {};
    this.value = '';
  }

  append(...children) { this.childNodes.push(...children); }
  add(child) { this.append(child); }
  addEventListener(event, listener) { this.events[event] = listener; }
  setAttribute() {}
  replaceChildren(...children) { this.childNodes = children[0].childNodes; }
}

function start(storage = new Map()) {
  const ids = Object.fromEntries(
    ['data', 'search', 'topic', 'unfinished', 'progress', 'report', 'exercises', 'storage']
      .map(id => [id, new Element()])
  );
  ids.data.textContent = payload;
  const clipboard = [];
  const document = {
    createElement: () => new Element(),
    createDocumentFragment: () => new Element(),
    getElementById: id => ids[id],
  };
  vm.runInNewContext(script, {
    document,
    Option: class { constructor(label, value) { Object.assign(this, { label, value }); } },
    localStorage: {
      getItem: key => storage.get(key),
      setItem: (key, value) => storage.set(key, value),
    },
    navigator: { clipboard: { writeText: async text => clipboard.push(text) } },
  });
  return { ids, clipboard, storage };
}

async function main() {
  const { ids, clipboard, storage } = start();
  assert.equal(ids.progress.max, entries.length);
  assert.equal(ids.progress.value, 0);
  ids.search.value = entries[0].title;
  ids.search.events.input();
  const firstCard = ids.exercises.childNodes[1];
  const [label, details] = firstCard.childNodes;
  const [check] = label.childNodes;
  check.checked = true;
  check.events.change();
  assert.equal(ids.progress.value, 1);
  assert.equal(start(storage).ids.progress.value, 1);

  const [, actions] = details.childNodes;
  const [, copy] = actions.childNodes;
  await copy.events.click();
  assert.equal(clipboard[0], entries[0].source);

  ids.unfinished.checked = true;
  ids.unfinished.events.change();
  assert.equal(ids.exercises.childNodes[0].textContent, 'No exercises match.');
  ids.search.value = '';
  ids.topic.value = 'NLTK';
  ids.topic.events.change();
  assert.equal(ids.exercises.childNodes[0].textContent, 'NLTK');
  console.log(`Verified offline index with ${entries.length} exercises, search, topic filter, progress storage and clipboard action.`);
}

main().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
