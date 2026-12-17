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
    result.replaceChildren('Size and SHA-256 match: ', link);
  }

  for (const picker of document.querySelectorAll('#identify, .download-check details')) {
    const input = picker.querySelector('input');
    const result = picker.querySelector('output');
    const identify = picker.id === 'identify';
    const bytes = Number(picker.dataset.bytes);
    input.addEventListener('change', async function () {
      const file = input.files[0];
      result.value = '';
      if (!file) return;
      // Web Crypto needs the entire file in memory. Reject wrong sizes first.
      const candidates = identify ? document.querySelectorAll(`[data-bytes="${file.size}"]`) : null;
      if (identify && !candidates.length) {
        result.value = 'No listed download has this size. Check that the download finished.';
        return;
      }
      if (!identify && file.size !== bytes) {
        result.value = `Wrong size: ${file.size.toLocaleString()} bytes. Expected ${bytes.toLocaleString()}. Check the version and platform.`;
        return;
      }
      input.disabled = true;
      result.value = 'Checking SHA-256…';
      try {
        const hash = await crypto.subtle.digest('SHA-256', await file.arrayBuffer());
        const actual = Array.from(new Uint8Array(hash), b => b.toString(16).padStart(2, '0')).join('');
        if (identify) {
          for (const entry of candidates) {
            if (digest(entry) === actual) {
              showMatch(result, entry);
              return;
            }
          }
          result.value = 'No SHA-256 match. Don’t open this file. Check its source and version.';
        } else {
          result.value = actual === digest(picker) ? 'Size and SHA-256 match this download.' :
            'SHA-256 mismatch. Don’t open this file. Try another copy.';
        }
      } catch {
        result.value = 'Could not check the file. Compare the SHA-256 manually.';
      } finally {
        input.disabled = false;
      }
    });
    picker.hidden = false;
  }
})();
