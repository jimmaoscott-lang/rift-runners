# Prewritten code for AI Studio

Mr. Scott's decision (December 6, 2026): where a prompt's work is logic or data with no graphics, Claude writes the code ahead of time, tests it on its own copy of the Studio build, and stores it here. AI Studio copies it in. AI Studio still owns everything a student sees: layout, look, art, animation and recorded audio.

## How it works

- Each prompt that has prewritten code has a folder here named for it, for example `studio-code/S-112/`.
- The folder's `README.md` says what each file is, which Studio file it goes into, the exact place, and what Claude tested.
- Whole new files are copied in whole. Changes to existing files come as snippet files that show each changed function in full, plus a `.patch` file for reference.
- Every folder names the Studio commit the code was tested on. If the Studio file has changed since then in a way the code does not expect, AI Studio stops and tells Mr. Scott.

## Rules for AI Studio

1. Use a folder only when Mr. Scott runs that prompt. Never run ahead.
2. Copy the code exactly. Do not retype, reorder, rename or "improve" it. The numbers and text were tested as written.
3. The prompt in `docs/STUDIO-PROMPTS.md` is still the task. It says which steps use prewritten code and which steps (looks, clips) are yours.
4. After copying, run `npm run lint` and `npm run build` as the prompt says, and report anything that did not fit.

## Rules for Claude

- Claude never pushes to the Studio repo. Code reaches the Studio only through a prompt Mr. Scott runs.
- Prewrite logic and data only: speech rules, Lab and robot code, word lists, settings and save logic. For on-screen parts, a tested starting point is fine, and the prompt says the look is AI Studio's.
- Test before shipping: lint, build, and the checks in the prompt's "Claude tests after" list, on a scratch copy.
- Keep each folder small. Long rewrites of big existing files are risky to copy, so split them or leave them as written instructions.
