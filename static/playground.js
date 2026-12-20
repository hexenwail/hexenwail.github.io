(() => {
  const repo = 'hexenwail/hexenwail';
  const origin = `https://raw.githubusercontent.com/${repo}/playground/`;
  const demo = {
    // The same third-party archive and digest as web/lib/demo-fetch.js.
    url: 'https://archive.org/cors/hexen2demo_nov1997-linux-x86_64/hexen2demo_nov1997-linux-x86_64.tgz',
    bytes: 13244368,
    sha256: 'e26e0f2de6f8fba9577d6ffcf9e3548c291325443b626f46fd83f57709ce45be'
  };
  const builds = document.getElementById('playground-builds');
  const status = document.getElementById('playground-status');
  const session = document.getElementById('playground-session');
  const screen = document.getElementById('playground-screen');
  const stop = document.getElementById('playground-stop');
  let active;

  async function download(url, limit, signal) {
    const response = await fetch(url, {
      credentials: 'omit', referrerPolicy: 'no-referrer', redirect: 'error', signal
    });
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const reader = response.body.getReader();
    const result = new Uint8Array(limit);
    let offset = 0;
    while (true) {
      const { done, value } = await reader.read();
      if (done) return result.subarray(0, offset);
      if (offset + value.length > limit) {
        await reader.cancel();
        throw new Error('Oversized download');
      }
      result.set(value, offset);
      offset += value.length;
    }
  }

  async function verified(url, info, signal) {
    const data = await download(url, info.bytes, signal);
    const digest = new Uint8Array(await crypto.subtle.digest('SHA-256', data));
    const hex = Array.from(digest, n => n.toString(16).padStart(2, '0')).join('');
    if (data.length !== info.bytes || hex !== info.sha256) throw new Error('Wrong download');
    return data;
  }

  // This function runs ONLY inside the opaque inner frame. No PR text is
  // interpolated into HTML or evaluated by the development page.
  function player() {
    const canvas = document.getElementById('canvas');
    const error = () => { document.body.textContent = 'Preview failed. Check WebGL 2 or try another build.'; };
    window.onerror = error;
    window.onunhandledrejection = error;
    // WebRTC is not covered by connect-src. The demo needs no peers.
    delete window.RTCPeerConnection;
    delete window.webkitRTCPeerConnection;
    window.onmessage = async event => {
      if (event.source !== parent.parent) return;
      window.onmessage = null;
      const { engine, archive } = event.data;
      // The entire compressed archive was pinned before transfer. Read
      // only its data1 subtree, never the bundled native executables.
      const stream = new Blob([archive]).stream().pipeThrough(new DecompressionStream('gzip'));
      const tar = new Uint8Array(await new Response(stream).arrayBuffer());
      const decoder = new TextDecoder();
      function field(start, size) {
        return decoder.decode(tar.subarray(start, start + size)).split('\0', 1)[0];
      }
      const jsEnd = 4 + new DataView(engine.buffer).getUint32(0, true);
      window.Module = {
        canvas, noInitialRun: true, onAbort: error,
        instantiateWasm(imports, ready) {
          WebAssembly.instantiate(engine.subarray(jsEnd), imports).then(result => ready(result.instance));
          return {};
        },
        onRuntimeInitialized() {
          const fs = Module.FS;
          fs.mkdirTree('/persistent/data1/maps');
          const root = 'hexen2demo_nov1997/';
          for (let i = 0; tar[i];) {
            const name = field(i, 100);
            const size = parseInt(field(i + 124, 12), 8);
            i += 512;
            if (size && name.startsWith(root + 'data1/')) {
              fs.writeFile('/persistent/' + name.slice(root.length), tar.subarray(i, i + size));
            }
            i += Math.ceil(size / 512) * 512;
          }
          // Release the startup callbacks and their archive buffers.
          delete Module.onRuntimeInitialized;
          delete Module.instantiateWasm;
          document.getElementById('loading').remove();
          Module.callMain(['-basedir', '/persistent', '+map', 'demo1']);
          // Only bootstrap rejections are fatal. SDL owns pointer lock;
          // browsers can decline its requests during normal keyboard play.
          window.onunhandledrejection = null;
          window.addEventListener('keydown', event => {
            if (event.key.startsWith('Arrow') || event.key === ' ') event.preventDefault();
          });
        }
      };
      canvas.oncontextmenu = e => e.preventDefault();
      canvas.onclick = () => canvas.focus();
      const script = document.createElement('script');
      script.textContent = decoder.decode(engine.subarray(4, jsEnd));
      document.body.append(script);
      script.remove();
    };
  }

  function mount(engine, archive) {
    // The extra outer frame owns the inner frame's navigation policy.
    // Both inherit an opaque sandbox; no same-origin, popups, forms,
    // workers, connections, downloads or top-level navigation.
    const sandbox = 'allow-scripts allow-pointer-lock';
    const frame = document.createElement('iframe');
    frame.title = 'Hexenwail PR playground';
    frame.setAttribute('sandbox', sandbox);
    frame.referrerPolicy = 'no-referrer';
    frame.style.cssText = 'display:block;border:none;width:100%;max-width:min(800px,105vh);aspect-ratio:4/3';
    const game = document.createElement('iframe');
    game.title = 'Hexen II demo';
    game.setAttribute('sandbox', sandbox);
    game.srcdoc = `<!doctype html><style>body{margin:0;background:black;color:white}canvas{width:100%;height:100vh;display:block}</style>
      <div id="loading">Starting demo1…</div>
      <canvas tabindex="0" id="canvas" width="800" height="600"></canvas><script>(${player})();</script>`;
    frame.srcdoc = `<!doctype html><meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'unsafe-inline' 'wasm-unsafe-eval'; style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'">
      <meta http-equiv="x-dns-prefetch-control" content="off"><style>body{margin:0}iframe{width:100%;height:100vh;border:none;display:block}</style>${game.outerHTML}`;
    frame.onload = () => {
      frame.onload = null;
      frame.contentWindow.frames[0].postMessage({ engine, archive }, '*', [engine.buffer, archive.buffer]);
    };
    screen.append(frame);
  }

  function close(message) {
    active?.abort();
    active = null;
    screen.replaceChildren();
    session.hidden = true;
    builds.hidden = false;
    status.textContent = message;
  }
  stop.onclick = () => close('Preview stopped.');

  async function play(build) {
    const controller = new AbortController();
    active = controller;
    const timeout = setTimeout(() => controller.abort(), 90000);
    const label = `PR #${build.pr} · ${build.sha.slice(0, 12)}`;
    builds.hidden = true;
    session.hidden = false;
    status.textContent = `Downloading and verifying ${label} and the demo…`;
    try {
      const [engine, archive] = await Promise.all([
        verified(`${origin}${build.sha256}.hwp`, build, controller.signal),
        verified(demo.url, demo, controller.signal)
      ]);
      if (active !== controller) return;
      mount(engine, archive);
      status.textContent = label;
      session.scrollIntoView({ block: 'nearest' });
    } catch {
      if (active === controller) close('Could not load or verify the build and demo. Check your connection and refresh.');
    } finally {
      clearTimeout(timeout);
    }
  }

  function entry(build) {
    const item = document.createElement('li');
    const playButton = document.createElement('button');
    playButton.type = 'button';
    playButton.textContent = `Play PR #${build.pr}`;
    playButton.onclick = () => play(build);
    item.append(playButton);
    for (const [path, text] of [[`pull/${build.pr}`, 'Review PR'], [`commit/${build.sha}`, build.sha.slice(0, 12)], [`actions/runs/${build.run}`, 'Build log']]) {
      const link = document.createElement('a');
      link.href = `https://github.com/${repo}/${path}`;
      link.textContent = text;
      item.append(' · ', link);
    }
    return item;
  }

  async function list() {
    if (!window.isSecureContext || !window.DecompressionStream || !('sandbox' in document.createElement('iframe'))) {
      status.textContent = 'Previews need HTTPS and a current browser with WebGL 2.';
      return;
    }
    status.textContent = 'Checking for previews…';
    try {
      const raw = await download(`${origin}builds.json`, 4096, AbortSignal.timeout(8000));
      const data = JSON.parse(new TextDecoder().decode(raw));
      const positive = n => Number.isSafeInteger(n) && n > 0;
      if (!Array.isArray(data) || !data.length || data.length > 3 || data.some(b =>
        !positive(b.pr) || !positive(b.run) || !positive(b.bytes) || b.bytes > 32 * 1024 ** 2 ||
        typeof b.sha !== 'string' || !/^[a-f0-9]{40}$/.test(b.sha) ||
        typeof b.sha256 !== 'string' || !/^[a-f0-9]{64}$/.test(b.sha256))) {
        throw new Error('Invalid playground manifest');
      }
      builds.replaceChildren(...data.map(entry));
      builds.hidden = false;
      status.textContent = '';
    } catch {
      status.textContent = 'No previews available. Check the workflow below or refresh when online.';
    }
  }
  list();
})();
