// The links in the page work without these public, read-only GitHub requests.
(() => {
  const repo = 'hexenwail/hexenwail';
  const notice = document.getElementById('github-status');
  const controller = new AbortController();
  const timeout = setTimeout(() => controller.abort(), 8000);

  async function get(path, base = `repos/${repo}`) {
    const response = await fetch(`https://api.github.com/${base}/${path}`, {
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
      const meta = item.querySelector('.pagemeta');
      if (channel === 'nightly') {
        const mirror = document.createElement('a');
        mirror.href = `https://nightly.link/${repo}/actions/artifacts/${file.id}.zip`;
        mirror.textContent = `${platform} ZIP`;
        mirror.title = `Download ${file.name} via nightly.link`;
        mirror.referrerPolicy = 'no-referrer';
        a.textContent = `${platform} on GitHub`;
        meta.append(mirror);
      }
      meta.append(a);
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
    if (pushes.length) {
      const latest = pushes[0];
      document.getElementById('release-ci').replaceChildren('Latest master run · ',
        link(`commit/${latest.head_sha}`, latest.head_sha.slice(0, 8)), ' ', runLink(latest));
    }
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
    const list = document.getElementById('milestones');
    const open = await get('milestones?state=open&per_page=100');
    if (!open.length) list.append(row('No open milestones'));
    for (const milestone of open) {
      if (!Number.isSafeInteger(milestone.number)) continue;
      const total = milestone.open_issues + milestone.closed_issues;
      const item = row(link(`milestone/${milestone.number}`, milestone.title),
        `${milestone.closed_issues} of ${total} closed · ${milestone.open_issues} open`);
      if (total) {
        const progress = document.createElement('progress');
        progress.max = total;
        progress.value = milestone.closed_issues;
        progress.setAttribute('aria-label', milestone.title);
        item.append(progress);
      }
      list.append(item);
    }
  }

  async function issues(label, name) {
    const q = encodeURIComponent(`repo:${repo} is:issue is:open label:${label}`);
    const result = await get(`issues?q=${q}&per_page=5`, 'search');
    if (result.incomplete_results) throw new Error('Incomplete issue search');
    const list = document.getElementById('release-issues');
    const item = row(link(`issues?q=${q}`, `${name}: ${result.total_count} open`));
    for (const issue of result.items) {
      if (!Number.isSafeInteger(issue.number)) continue;
      const line = document.createElement('div');
      line.append(link(`issues/${issue.number}`, `#${issue.number} ${issue.title}`));
      item.append(line);
    }
    if (label === 'P0') list.prepend(item);
    else list.append(item);
  }

  async function changelog() {
    const { tag_name: tag } = await get('releases/latest');
    const compare = `compare/${encodeURIComponent(tag)}...master`;
    const delta = document.getElementById('release-delta');
    delta.replaceChildren(link(compare, `Compare ${tag} with master`));
    // The unpaginated compare API returns the most recent 250, oldest first.
    const { commits, total_commits: total } = await get(compare);
    delta.append(` · ${total} commit${total === 1 ? '' : 's'}`);
    if (total > commits.length) delta.append(` (showing the latest ${commits.length})`);
    const groups = { feat: [], fix: [], perf: [], other: [] };
    for (const { sha, commit } of commits.reverse()) {
      if (!/^[a-f0-9]{40}$/.test(sha)) continue;
      const title = commit.message.split('\n', 1)[0];
      const kind = /^(feat|fix|perf)(?:\([^)]*\))?!?:/.exec(title)?.[1] || 'other';
      const item = document.createElement('li');
      item.append(link(`commit/${sha}`, title));
      groups[kind].push(item);
    }
    for (const [kind, title] of Object.entries({
      feat: 'Features', fix: 'Fixes', perf: 'Performance', other: 'Other changes'
    })) {
      const entries = groups[kind];
      if (!entries.length) continue;
      const details = document.createElement('details');
      const summary = document.createElement('summary');
      summary.textContent = `${title} (${entries.length})`;
      const list = document.createElement('ul');
      list.append(...entries);
      details.append(summary, list);
      document.getElementById('change-groups').append(details);
    }
  }

  notice.textContent = 'Checking GitHub…';
  Promise.allSettled([nightly(), changes(), previews(), milestones(), changelog(),
    issues('P0', 'P0 blockers'), issues('regression', 'Regressions')]).then(results => {
    clearTimeout(timeout);
    notice.textContent = results.some(result => result.status === 'rejected')
      ? 'Some GitHub updates are unavailable. Use the links below to check directly.'
      : 'Updated from GitHub on page load. Run dates are in UTC.';
  });
})();
