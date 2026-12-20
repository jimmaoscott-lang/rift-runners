# S-339 edits, as FIND/REPLACE pairs. Used by Claude to test; AI Studio applies the same pairs by hand from edits.txt.
EDITS = [
("src/lib/metrics.ts",
"  tapOnlyMode: boolean;\n  sealLength: SealLength;",
"  tapOnlyMode: boolean;\n  chromeBackup: boolean; // S-339: Teacher setting. Chrome's own speech engine (sends audio to Google). Off by default.\n  sealLength: SealLength;"),
("src/lib/metrics.ts",
"  tapOnlyMode: false,\n  sealLength: DEFAULT_SEAL_LENGTH,",
"  tapOnlyMode: false,\n  chromeBackup: false,\n  sealLength: DEFAULT_SEAL_LENGTH,"),
("src/lib/metrics.ts",
"    mergedSettings.tapOnlyMode = mergedSettings.tapOnlyMode === true;\n",
"    mergedSettings.tapOnlyMode = mergedSettings.tapOnlyMode === true;\n    mergedSettings.chromeBackup = mergedSettings.chromeBackup === true;\n"),
("src/lib/speech.ts",
"  private getSpeechRecCtor(): any {\n    if (typeof window === 'undefined') return null;\n",
"  // S-339: Chrome's own speech engine sends audio to Google. It runs only when a teacher turns it on.\n  private chromeBackupOn = false;\n\n  setChromeBackup(on: boolean): void {\n    this.chromeBackupOn = on;\n  }\n\n  private getSpeechRecCtor(): any {\n    if (!this.chromeBackupOn) return null;\n    if (typeof window === 'undefined') return null;\n"),
("src/App.tsx",
"    speech.setTapOnly(settings.tapOnlyMode === true);\n    if (settings.tapOnlyMode === true) {\n      setAzureStatus('off');",
"    speech.setTapOnly(settings.tapOnlyMode === true);\n    speech.setChromeBackup(settings.chromeBackup === true);\n    if (settings.tapOnlyMode === true) {\n      setAzureStatus('off');"),
("src/App.tsx",
"  const lastTapOnlyRef = useRef(settings.tapOnlyMode === true);",
"  // S-339: follow the Chrome backup switch as soon as a teacher changes it\n  useEffect(() => {\n    speech.setChromeBackup(settings.chromeBackup === true);\n  }, [settings.chromeBackup]);\n\n  const lastTapOnlyRef = useRef(settings.tapOnlyMode === true);"),
("src/components/SettingsModal.tsx",
"            {teacherMode && (\n              <div\n                data-testid=\"setting-seal-length\"",
"""            {teacherMode && !tapOnlyMode && (
              <div
                data-testid="setting-chrome-backup"
                className="flex flex-wrap items-center justify-between gap-3 rounded-xl border border-amber-400/40 bg-amber-950/20 p-3"
              >
                <div className="min-w-0 max-w-xl">
                  <div className="text-sm font-semibold text-white">Chrome backup checker</div>
                  <div className="text-xs text-slate-300">
                    On: if the speech scorer is busy or down, Chrome's own speech engine checks the word. Chrome sends that audio to Google. Off (the default): no audio goes to Google, and the student taps instead.
                  </div>
                </div>
                <button
                  type="button"
                  aria-label="Chrome backup checker"
                  onClick={() => {
                    sound.sfx('select');
                    update('chromeBackup', !(settings.chromeBackup === true));
                  }}
                  className={`rounded-lg px-4 py-2 text-xs font-bold transition-colors cursor-pointer whitespace-nowrap ${
                    settings.chromeBackup === true
                      ? 'bg-cyan-500 text-slate-950'
                      : 'border border-slate-700 bg-slate-900 text-slate-300'
                  }`}
                >
                  {settings.chromeBackup === true ? 'On' : 'Off'}
                </button>
              </div>
            )}

            {teacherMode && (
              <div
                data-testid="setting-seal-length\""""),
]
if __name__ == "__main__":
    import sys
    root = sys.argv[1]
    for f, a, b in EDITS:
        s = open(f"{root}/{f}").read()
        assert s.count(a) == 1, (f, a[:50], s.count(a))
        open(f"{root}/{f}", "w").write(s.replace(a, b))
    print("applied", len(EDITS))
