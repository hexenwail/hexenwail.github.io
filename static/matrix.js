(() => {
  const matrix = document.getElementById('matrix');
  const filters = document.getElementById('matrix-filters');
  if (filters) {
    const query = document.getElementById('matrix-query');
    const type = document.getElementById('matrix-type');
    const evidence = document.getElementById('matrix-evidence');
    const count = document.getElementById('matrix-count');
    const rows = document.getElementById('matrix-catalogue').rows;
    function filter() {
      const text = query.value.trim().toLowerCase();
      let visible = 0;
      for (const row of rows) {
        row.hidden = (type.value && type.value !== row.dataset.type) ||
          (evidence.value && evidence.value !== row.dataset.evidence) ||
          (text && !row.textContent.toLowerCase().includes(text));
        if (!row.hidden) visible++;
      }
      count.textContent = visible ? `${visible} of ${rows.length} releases` : 'No matching releases';
    }
    filters.addEventListener('input', filter);
    filters.hidden = false;
    filter();
  }

  const repo = 'hexenwail/hexenwail';
  const controller = new AbortController();
  const timeout = setTimeout(() => controller.abort(), 8000);
  async function get(path) {
    const response = await fetch(`https://api.github.com/repos/${repo}/actions/${path}`, {
      credentials: 'omit', referrerPolicy: 'no-referrer', redirect: 'error', signal: controller.signal
    });
    if (!response.ok) throw new Error(`GitHub: ${response.status}`);
    return response.json();
  }

  function link(path, text) {
    const a = document.createElement('a');
    a.href = `https://github.com/${repo}/actions/runs/${path}`;
    a.textContent = text;
    return a;
  }

  async function update(notice) {
    const workflow = notice.dataset.workflow;
    notice.textContent = '· Checking GitHub…';
    const data = await get(`workflows/${workflow}.yml/runs?event=push&branch=master&status=completed&per_page=1`);
    const run = data.workflow_runs[0];
    if (!Number.isSafeInteger(run?.id) || run.id <= 0 || run.head_branch !== 'master' ||
        run.event !== 'push' || run.status !== 'completed' || run.path !== `.github/workflows/${workflow}.yml` ||
        !/^[a-f0-9]{40}$/.test(run.head_sha) || !Number.isFinite(Date.parse(run.created_at))) {
      throw new Error('No matching run');
    }
    const date = new Date(run.created_at).toISOString().slice(0, 10);
    const { jobs } = await get(`runs/${run.id}/jobs?per_page=100`);
    notice.replaceChildren('· ', link(run.id, `${date} UTC · ${run.head_sha.slice(0, 8)}`));
    for (const row of matrix.querySelectorAll(`tr[data-source="${workflow}"]`)) {
      const job = jobs.find(item => item.run_id === run.id && item.head_sha === run.head_sha &&
        item.name === row.dataset.job && Number.isSafeInteger(item.id) && item.id > 0);
      const step = job?.steps?.find(item => item.name === row.dataset.step);
      if (step?.status !== 'completed' || !['success', 'failure', 'cancelled', 'skipped', 'timed_out', 'neutral'].includes(step.conclusion)) continue;
      const a = link(`${run.id}/job/${job.id}`, step.conclusion.replaceAll('_', ' '));
      if (step.conclusion === 'success') a.className = 'badge-ok';
      if (step.conclusion === 'failure' || step.conclusion === 'timed_out') a.className = 'badge-warn';
      row.lastElementChild.replaceChildren(a);
    }
  }

  const requests = Array.from(matrix.querySelectorAll('[data-workflow]'), notice =>
    update(notice).catch(() => { notice.textContent = '· Results unavailable. Check the history directly.'; })
  );
  Promise.all(requests).then(() => clearTimeout(timeout));
})();
