(function () {
  'use strict';
  if (!window.crypto || !crypto.subtle || !window.File || !File.prototype.arrayBuffer) return;

  function digest(entry) {
    return entry.dataset.sha256 || entry.parentElement.querySelector('span').textContent;
  }

  function showMatch(result, entry) {
    const row = entry.closest('.file-row');
    const link = document.createElement('a');
    if (row) {
      link.href = '#' + row.id;
      link.textContent = row.querySelector('h3').textContent.trim() + ' — ' +
        row.querySelector('.filename').textContent;
    } else {
      link.href = entry.href;
      link.textContent = entry.textContent;
    }
    result.replaceChildren('Matches ', link);
  }

  // A row check can start while the catalogue is checking a selection.
  let pending = Promise.resolve();
  async function hashFile(file) {
    try {
      const hash = await crypto.subtle.digest('SHA-256', await file.arrayBuffer());
      return Array.from(new Uint8Array(hash), b => b.toString(16).padStart(2, '0')).join('');
    } catch {
      return null;
    }
  }

  async function check(file, result, expected) {
    // Web Crypto needs the entire file in memory. Reject wrong sizes first.
    const candidates = expected ? null : document.querySelectorAll(`[data-bytes="${file.size}"]`);
    if (candidates && !candidates.length) {
      result.textContent = 'Unknown size. Check that the download finished.';
      return;
    }
    const bytes = expected && Number(expected.dataset.bytes);
    if (expected && file.size !== bytes) {
      result.textContent = `Wrong size: ${file.size.toLocaleString()} bytes. Expected ${bytes.toLocaleString()}. Check the version and platform.`;
      return;
    }
    result.textContent = 'Checking SHA-256…';
    pending = pending.then(() => hashFile(file));
    const actual = await pending;
    if (!actual) {
      result.textContent = 'Could not read or hash this file. Compare the SHA-256 manually.';
      return;
    }
    if (expected) {
      result.textContent = actual === digest(expected) ? 'Size and SHA-256 match this download.' :
        'SHA-256 mismatch. Don’t open this file. Try another copy.';
      return;
    }
    for (const entry of candidates) {
      if (digest(entry) === actual) {
        showMatch(result, entry);
        return true;
      }
    }
    result.textContent = 'SHA-256 mismatch. Don’t open this file.';
  }

  for (const picker of document.querySelectorAll('#identify, .download-check details')) {
    const input = picker.querySelector('input');
    const result = picker.querySelector('output');
    const list = picker.querySelector('ol');
    input.addEventListener('change', async function () {
      const files = input.files;
      result.value = '';
      if (list) {
        list.replaceChildren();
        list.hidden = !files.length;
      }
      if (!files.length) return;
      input.disabled = true;
      try {
        if (!list) {
          await check(files[0], result, picker);
          return;
        }
        let count = 0, matches = 0;
        for (const file of files) {
          result.value = `Checking ${++count} of ${files.length}…`;
          const item = document.createElement('li');
          const name = document.createElement('bdi');
          name.textContent = file.name;
          const message = document.createElement('span');
          item.append(name, ': ', message);
          list.append(item);
          if (await check(file, message)) matches++;
        }
        result.value = `${matches} of ${count} matched by size and SHA-256.`;
      } finally {
        input.disabled = false;
      }
    });
    picker.hidden = false;
  }
})();
