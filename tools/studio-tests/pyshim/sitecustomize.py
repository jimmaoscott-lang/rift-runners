import playwright.async_api._generated as g
_o = g.BrowserType.launch
async def launch(self, **kw):
    kw.setdefault('executable_path', '/opt/pw-browsers/chromium')
    kw['args'] = list(kw.get('args') or []) + ['--no-sandbox']
    return await _o(self, **kw)
g.BrowserType.launch = launch
