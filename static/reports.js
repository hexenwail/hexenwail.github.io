// The engine workflow publishes this feed independently of the Hugo site.
(() => {
  const repo = 'hexenwail/hexenwail';
  const feed = `https://raw.githubusercontent.com/${repo}/refs/heads/monthly-reports/reports.json`;
  const status = document.getElementById('reports-status');
  const date = new Intl.DateTimeFormat('en', { month: 'long', year: 'numeric', timeZone: 'UTC' });

  function text(tag, value) {
    if (typeof value !== 'string' || !value || value.length > 256) throw new Error('Invalid label');
    const node = document.createElement(tag);
    node.textContent = value;
    return node;
  }

  function link(path, title) {
    const a = text('a', title);
    a.href = `https://github.com/${repo}/${path}`;
    return a;
  }

  function render(month, report) {
    if (!/^\d{4}-(0[1-9]|1[0-2])$/.test(month) || !Number.isSafeInteger(report.discussion) ||
        report.discussion < 1 || !Array.isArray(report.highlights) || report.highlights.length > 12 ||
        !Array.isArray(report.releases) || report.releases.length > 5) throw new Error('Invalid report');
    const details = document.createElement('details');
    const heading = text('summary', date.format(new Date(`${month}-01T00:00:00Z`)));
    details.append(heading, text('p', report.summary));
    if (report.highlights.length) {
      const list = document.createElement('ul');
      for (const change of report.highlights) {
        if (typeof change.sha !== 'string' || !/^[0-9a-f]{40}$/.test(change.sha)) throw new Error('Invalid commit');
        const li = document.createElement('li');
        li.append(text('strong', change.area), ': ', link(`commit/${change.sha}`, change.title));
        list.append(li);
      }
      details.append(list);
    }
    if (report.releases.length) {
      const releases = text('p', 'Latest releases this month: ');
      report.releases.forEach(({ tag, preview }, i) => {
        if (tag === '.' || tag === '..' || typeof preview !== 'boolean') throw new Error('Invalid release');
        if (i) releases.append(' · ');
        releases.append(link(`releases/tag/${encodeURIComponent(tag)}`, tag));
        if (preview) releases.append(' (pre-release)');
      });
      details.append(releases);
    }
    details.append(link(`discussions/${report.discussion}`, 'Discuss this report'));
    return details;
  }

  async function load() {
    const controller = new AbortController();
    const timeout = setTimeout(() => controller.abort(), 8000);
    try {
      const response = await fetch(feed, {
        credentials: 'omit', referrerPolicy: 'no-referrer', redirect: 'error', signal: controller.signal
      });
      if (!response.ok) throw new Error('Reports unavailable');
      const reports = await response.json();
      const months = Object.keys(reports).sort().reverse().slice(0, 12);
      if (!months.length) throw new Error('No reports');
      const items = months.map(month => render(month, reports[month]));
      items[0].open = true;
      document.getElementById('reports-list').replaceChildren(...items);
    } catch {
      status.textContent = 'Reports couldn’t load here. Use the GitHub link above.';
    } finally {
      clearTimeout(timeout);
    }
  }

  load();
})();
