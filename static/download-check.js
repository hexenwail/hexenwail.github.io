(function () {
  'use strict';
  if (!window.crypto || !crypto.subtle || !window.File || !File.prototype.arrayBuffer) return;

  for (const picker of document.querySelectorAll('.download-check details')) {
    const input = picker.querySelector('input');
    const result = picker.querySelector('output');
    const bytes = Number(picker.dataset.bytes);
    const expected = picker.parentElement.querySelector('span').textContent;
    input.addEventListener('change', async function () {
      const file = input.files[0];
      result.value = '';
      if (!file) return;
      // Web Crypto needs the entire file in memory. Reject wrong sizes first.
      if (file.size !== bytes) {
        result.value = `Wrong size: ${file.size.toLocaleString()} bytes. Expected ${bytes.toLocaleString()}. Check the version and platform.`;
        return;
      }
      input.disabled = true;
      result.value = 'Checking SHA-256…';
      try {
        const hash = await crypto.subtle.digest('SHA-256', await file.arrayBuffer());
        const actual = Array.from(new Uint8Array(hash), b => b.toString(16).padStart(2, '0')).join('');
        result.value = actual === expected ? 'Size and SHA-256 match this download.' :
          'SHA-256 mismatch. Don’t open this file. Try another copy.';
      } catch {
        result.value = 'Could not check the file. Compare the SHA-256 manually.';
      } finally {
        input.disabled = false;
      }
    });
    picker.hidden = false;
  }
})();
