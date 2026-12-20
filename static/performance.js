(() => {
  const get = name => document.getElementById(`renderer-${name}`);
  const source = get('data').href;
  const slider = get('slider');
  const split = get('split');
  const scene = get('scene');
  const metrics = [
    ['fps', 'FPS', 2], ['frame_ms', 'ms/frame', 3], ['texture_mib_estimate', 'Texture MiB', 3],
    ['particle_ssbo_kib', 'Particle KiB', 0], ['live_textures', 'Textures', 0]
  ];
  let selected;

  function valid(row) {
    const count = n => Number.isFinite(n) && n >= 0;
    const sha = s => typeof s === 'string' && /^[a-f0-9]{40}$/.test(s);
    const hash = s => typeof s === 'string' && /^[a-f0-9]{64}$/.test(s);
    return Number.isSafeInteger(row?.run) && row.run > 0 && typeof row.date === 'string' &&
      /^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ$/.test(row.date) &&
      [row.reference, row.current].every(side => sha(side?.sha) && metrics.every(([key]) => count(side[key]))) &&
      ['channel_tolerance', 'frame_ms_pct', 'texture_mib_estimate_pct', 'particle_ssbo_kib_pct']
        .every(key => count(row.thresholds?.[key])) &&
      ['synth1-room', 'synth2-spawn'].every(name => {
        const view = row.views?.[name];
        return hash(view?.reference) && hash(view.current) && hash(view.diff) &&
          typeof view.passed === 'boolean' && count(view.off_pixels) &&
          (view.psnr_db === undefined || count(view.psnr_db));
      });
  }

  function link(path, text) {
    const a = document.createElement('a');
    a.href = `https://github.com/hexenwail/hexenwail/${path}`;
    a.textContent = text;
    return a;
  }

  function change(row, key) {
    const before = row.reference[key];
    const pct = before ? (row.current[key] - before) * 100 / before : null;
    const span = document.createElement('span');
    span.textContent = pct === null ? '—' : `${pct > 0 ? '+' : ''}${pct.toFixed(1)}%`;
    if (pct > row.thresholds[`${key}_pct`]) {
      span.className = 'warning';
      span.append(' alert');
    }
    return span;
  }

  function addRun(row, index) {
    const tr = get('runs').insertRow();
    const label = document.createElement('label');
    const radio = document.createElement('input');
    radio.type = 'radio';
    radio.name = 'renderer-run';
    radio.checked = index === 0;
    radio.addEventListener('change', () => select(row));
    label.append(radio, ' ', row.current.sha.slice(0, 8));
    tr.insertCell().append(label);
    tr.insertCell().append(link(`actions/runs/${row.run}`, row.date.slice(0, 16).replace('T', ' ')));
    for (const [key, , digits] of metrics) {
      if (key === 'live_textures') continue;
      const delta = change(row, key);
      delta.classList.add('small');
      tr.insertCell().append(row.current[key].toFixed(digits), delta);
    }
    const result = tr.insertCell();
    const views = [row.views['synth1-room'], row.views['synth2-spawn']];
    if (views.some(view => !view.passed)) {
      result.textContent = 'Failed';
      result.className = 'warning';
    } else {
      result.textContent = views.some(view => view.psnr_db !== undefined) ? 'Changed' : 'Identical';
    }
  }

  function select(row) {
    selected = row;
    const commit = side => link(`commit/${side.sha}`, side.sha.slice(0, 8));
    get('pair').replaceChildren(commit(row.reference), ' → ', commit(row.current), ' · ',
      link(`actions/runs/${row.run}`, 'CI run'));
    const body = get('metrics');
    body.replaceChildren();
    for (const [key, label, digits] of metrics) {
      const tr = body.insertRow();
      tr.insertCell().textContent = label;
      tr.insertCell().textContent = row.reference[key].toFixed(digits);
      tr.insertCell().textContent = row.current[key].toFixed(digits);
      tr.insertCell().append(change(row, key));
    }
    showScene();
  }

  async function showScene() {
    const view = selected.views[scene.value];
    const score = view.psnr_db === undefined ? 'Identical frames' :
      `${view.psnr_db.toFixed(2)} dB PSNR · ${view.off_pixels} pixels off by more than ${selected.thresholds.channel_tolerance}`;
    get('score').textContent = `${view.passed ? 'Pass' : 'Fail'} · ${score}`;
    get('frames').hidden = true;
    get('loading').textContent = 'Loading frames…';
    const url = hash => new URL(`images/${hash}.png`, source).href;
    get('diff').href = url(view.diff);
    const images = ['before', 'after'].map((side, i) => {
      const image = new Image(640, 480);
      image.alt = `${scene.selectedOptions[0].text}, ${side}`;
      image.referrerPolicy = 'no-referrer';
      image.src = get(side).href = url(i ? view.current : view.reference);
      return image;
    });
    split.replaceChildren(...images);
    // A new run or scene may be selected before both frames arrive.
    try {
      await Promise.all(images.map(image => image.decode()));
      if (split.firstChild !== images[0]) return;
      get('loading').textContent = '';
      get('frames').hidden = false;
    } catch {
      if (split.firstChild === images[0]) get('loading').textContent = 'Frames unavailable. Try the PNG or CI links.';
    }
  }

  function position() {
    split.style.setProperty('--split', `${slider.value}%`);
    slider.setAttribute('aria-valuetext', `${slider.value}% before, ${100 - slider.value}% after`);
  }

  function drag(event) {
    if (!split.hasPointerCapture(event.pointerId)) return;
    const box = split.getBoundingClientRect();
    slider.value = (event.clientX - box.left) * 100 / box.width;
    position();
  }

  split.addEventListener('pointerdown', event => {
    if (event.button !== 0 || !event.isPrimary) return;
    split.setPointerCapture(event.pointerId);
    drag(event);
  });
  split.addEventListener('pointermove', drag);
  slider.addEventListener('input', position);
  scene.addEventListener('change', showScene);
  position();

  async function load() {
    const controller = new AbortController();
    const timeout = setTimeout(() => controller.abort(), 8000);
    const status = get('status');
    status.textContent = 'Loading renderer history…';
    try {
      const response = await fetch(source, {
        credentials: 'omit', referrerPolicy: 'no-referrer', redirect: 'error', signal: controller.signal
      });
      if (!response.ok) throw new Error('No history');
      const data = await response.json();
      const rows = data.slice(0, 100).filter(valid);
      if (!rows.length) throw new Error('No comparisons');
      rows.forEach(addRun);
      select(rows[0]);
      status.textContent = `Select a commit to compare its frames. Showing ${rows.length} recent ${rows.length === 1 ? 'comparison' : 'comparisons'}, newest first.`;
      get('results').hidden = false;
    } catch {
      status.textContent = 'Renderer history is unavailable. Check the CI run summaries above.';
    } finally {
      clearTimeout(timeout);
    }
  }
  load();
})();
