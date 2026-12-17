(function () {
  'use strict';
  const field = document.getElementById('flag-value');
  const result = document.getElementById('flag-result');
  const boxes = document.querySelectorAll('.flag-bit');

  function render() {
    const text = field.value.trim();
    const value = Number(text);
    // Spawnflags is a single-precision game field. Above 24 bits changing
    // the lowest bit can round back to the original value when the map loads.
    const valid = /^\d+$/.test(text) && value <= 16777215;
    field.setAttribute('aria-invalid', String(!valid));
    const selected = new Map();
    let other = value;
    for (const box of boxes) {
      const bit = Number(box.value);
      box.disabled = !valid;
      box.checked = valid && (value & bit) !== 0;
      // Some games give the same bit different names. Show both rows,
      // but include the bit only once in the sum.
      if (box.checked) {
        const name = box.labels[0].textContent.trim();
        selected.set(bit, selected.has(bit) ? selected.get(bit) + ' / ' + name : name);
        other &= ~bit;
      }
    }
    if (!valid) {
      result.value = 'Enter a whole number from 0 to 16777215.';
      return;
    }
    const parts = [];
    for (const [bit, name] of selected) parts.push(name + ' (' + bit + ')');
    if (other) parts.push(other + ' outside this table');
    result.value = parts.length ? parts.join(' + ') : 'No flags set';
  }

  field.addEventListener('input', render);
  for (const box of boxes) {
    box.hidden = false;
    box.addEventListener('change', function () {
      const value = Number(field.value);
      field.value = box.checked ? value | box.value : value & ~box.value;
      render();
    });
  }
  render();
  document.getElementById('flag-picker').hidden = false;
})();
