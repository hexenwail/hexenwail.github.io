// The links in the page work without these public, read-only GitHub requests.
(() => {
  const repo = 'hexenwail/hexenwail';
  const notice = document.getElementById('github-status');
  const controller = new AbortController();
  const timeout = setTimeout(() => controller.abort(), 8000);

  async function get(path) {
    const response = await fetch(`https://api.github.com/repos/${repo}/${path}`, {
      credentials: 'omit', referrerPolicy: 'no-referrer', redirect: 'error', signal: controller.signal
    });
    if (!response.ok) throw new Error(`GitHub: ${response.status}`);
    return response.json();
  }

  function link(path, title) {
    const a = document.createElement('a');
    a.href = `https://github.com/${repo}/${path}`;
    a.textContent = title;
    return a;
  }

  function row(title, ...details) {
    const item = document.createElement('li');
    const meta = document.createElement('div');
    meta.className = 'pagemeta';
    meta.append(...details);
    item.append(title, meta);
    return item;
  }

  function runLink(run) {
    const state = run.conclusion || run.status;
    const a = link(`actions/runs/${run.id}`, `CI #${run.run_number}: ${state.replaceAll('_', ' ')}`);
    a.className = 'badge';
    if (state === 'success') a.classList.add('badge-ok');
    if (state === 'failure' || state === 'timed_out') a.classList.add('badge-warn');
    return a;
  }

  async function runs(workflow, filters, count) {
    const data = await get(`actions/workflows/${workflow}.yml/runs?${filters}&per_page=${count}`);
    return data.workflow_runs.filter(run => Number.isSafeInteger(run.id) && /^[a-f0-9]{40}$/.test(run.head_sha));
  }

  function downloads(item, run, artifacts, channel) {
    for (const file of artifacts) {
      if (file.expired || file.workflow_run?.id !== run.id || !Number.isSafeInteger(file.id)) continue;
      const match = /^hexenwail-(nightly|pr-\d+)-(linux|windows)-([a-f0-9]{12})\.zip$/.exec(file.name);
      // Merged and fork runs can lose their PR association. The exact CI
      // run ID above still identifies the build; never accept a nightly here.
      if (!match || (channel ? match[1] !== channel : !match[1].startsWith('pr-'))) continue;
      const platform = match[2] === 'linux' ? 'Linux' : 'Windows';
      const a = link(`actions/runs/${run.id}/artifacts/${file.id}`, `${platform} ZIP`);
      a.title = `Sign in to download ${file.name}`;
      item.querySelector('.pagemeta').append(a);
    }
  }

  async function nightly() {
    const filters = 'event=schedule&branch=master';
    const [latest] = await runs('tester-build', filters, 1);
    const list = document.getElementById('nightly');
    if (!latest) {
      list.before('No scheduled runs yet. ');
      return;
    }
    let success = latest;
    if (latest.conclusion !== 'success') {
      list.append(row('Latest attempt', latest.created_at.slice(0, 10), runLink(latest)));
      [success] = await runs('tester-build', `${filters}&status=success`, 1);
    }
    if (success) {
      const item = row(link(`actions/runs/${success.id}`, 'Latest successful nightly'),
        success.created_at.slice(0, 10), link(`commit/${success.head_sha}`, success.head_sha.slice(0, 8)));
      list.append(item);
      const { artifacts } = await get(`actions/runs/${success.id}/artifacts`);
      downloads(item, success, artifacts, 'nightly');
    }
  }

  async function changes() {
    const pushes = await runs('ci', 'event=push&branch=master', 4);
    for (const run of pushes) {
      const title = run.head_commit?.message.split('\n', 1)[0] || run.display_title;
      document.getElementById('commits').append(row(link(`commit/${run.head_sha}`, title),
        run.created_at.slice(0, 10), runLink(run)));
    }
  }

  async function previews() {
    const recent = await runs('ci', 'event=pull_request', 12);
    // GitHub may omit the PR number after a merge. Keep only the newest
    // run per source branch, including when the newest attempt failed.
    const branches = new Set();
    const pulls = recent.filter(run => {
      const key = run.head_repository && run.head_branch
        ? `${run.head_repository.id}:${run.head_branch}` : run.id;
      if (branches.has(key)) return false;
      branches.add(key);
      return true;
    }).slice(0, 3);
    const list = document.getElementById('previews');
    const items = pulls.map(run => {
      const number = run.pull_requests[0]?.number;
      const title = Number.isSafeInteger(number)
        ? link(`pull/${number}`, `PR #${number}: ${run.display_title}`)
        : link(`actions/runs/${run.id}`, run.display_title);
      const item = row(title, run.created_at.slice(0, 10), runLink(run));
      list.append(item);
      return item;
    });
    // A green run need not have an unexpired preview. Only identify ZIPs
    // actually listed for these CI runs, without one request per run.
    if (!pulls.length) return;
    const { artifacts } = await get('actions/artifacts?per_page=100');
    pulls.forEach((run, index) => {
      const number = run.pull_requests[0]?.number;
      downloads(items[index], run, artifacts, Number.isSafeInteger(number) ? `pr-${number}` : null);
    });
  }

  async function milestones() {
    const open = await get('milestones?state=open&per_page=3');
    for (const milestone of open) {
      if (!Number.isSafeInteger(milestone.number)) continue;
      document.getElementById('milestones').append(row(link(`milestone/${milestone.number}`, milestone.title),
        `${milestone.open_issues} open · ${milestone.closed_issues} closed`));
    }
  }

  notice.textContent = 'Checking GitHub…';
  Promise.allSettled([nightly(), changes(), previews(), milestones()]).then(results => {
    clearTimeout(timeout);
    notice.textContent = results.some(result => result.status === 'rejected')
      ? 'Some GitHub updates are unavailable. Use the links below to check directly.'
      : 'Updated from GitHub on page load. Run dates are in UTC.';
  });
})();
