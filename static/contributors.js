// Keep the account lists current between site publications. No tokens or emails.
(async () => {
  async function populate(list) {
    const repo = `hexenwail/${list.dataset.contributors}`;
    const people = new Set();
    for (let page = 1; ; page++) {
      const response = await fetch(`https://api.github.com/repos/${repo}/contributors?per_page=100&page=${page}`, {
        credentials: 'omit', referrerPolicy: 'no-referrer', redirect: 'error', signal: AbortSignal.timeout(8000)
      });
      if (!response.ok) throw new Error('GitHub unavailable');
      const entries = await response.json();
      for (const { login, type } of entries) {
        if (type === 'User' && /^[a-z0-9-]+$/i.test(login)) people.add(login);
      }
      if (entries.length < 100) break;
    }
    for (const name of [...people].sort((a, b) => a.localeCompare(b, 'en'))) {
      const link = document.createElement('a');
      link.href = `https://github.com/${repo}/commits/?author=${name}`;
      link.textContent = `@${name}`;
      const item = document.createElement('li');
      item.append(link);
      list.append(item);
    }
  }

  for (const list of document.querySelectorAll('[data-contributors]')) {
    populate(list).catch(() => list.before('Names unavailable. '));
  }
})();
