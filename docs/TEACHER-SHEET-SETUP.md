# Setting up the teacher report Sheet

For Mr. Scott (or any teacher). About 15 minutes. Do it first on a personal Google account as a test, then again on the work account (the district) for the real Sheet. Nothing here touches the game.

## A. Make the Sheet and paste the script

1. In Google Drive, make a new blank Google Sheet. Name it "Rift Runners report".
2. In the Sheet: **Extensions**, then **Apps Script**. A code page opens in a new tab.
3. Delete everything on that page.
4. Open https://github.com/jimmaoscott-lang/rift-runners/blob/main/tools/apps-script/report/Code.gs , press the **Copy raw file** button (two squares, top right of the code), and paste it into the Apps Script page.
5. Press the **Save** button (the disk icon).

## B. Deploy it

1. Press the blue **Deploy** button, then **New deployment**.
2. Next to "Select type", press the gear and pick **Web app**.
3. Description: `Rift Runners report`.
4. **Execute as:** Me.
5. **Who has access:** Anyone.
6. Press **Deploy**. Google asks you to allow access: press **Authorize access**, pick your account. If it says "Google hasn't verified this app", press **Advanced**, then **Go to Rift Runners report (unsafe)**, then **Allow**. (It is your own script; Google says this about every new script.)
7. Copy the **Web app URL** (it ends in `/exec`). Keep it in a note for now.

If the work account will not let you pick "Anyone" or the deploy fails, stop and tell Claude. That is the answer we need, and the fallback is "Copy my report".

## C. Set up the tabs and make codes

1. Go back to the Sheet tab and reload the page. A **Rift Runners** menu appears at the top (it can take a few seconds).
2. **Rift Runners**, then **Set up the tabs**. Google asks for permission once more; allow it.
3. **Rift Runners**, then **Make 5 student codes**. Five codes appear on the Roster tab.
4. Write each student's name next to a code **on paper or in your own private file, never in this Sheet**. The Note column is for things like "group A", never names.

## D. Check it works

1. Open the test links page and pick **Sheet check** (https://jimmaoscott-lang.github.io/rift-runners/sheet-check.html).
2. Paste the web app address and press **Send a test record**. It should say "It worked", and the Sheet's Checks tab gets a new row.
3. **The real test:** do step 2 again on a device that is not signed in to your district account: your phone on cell data, or a Chrome guest window. If that also says "It worked", students at home can send.
4. Send Claude one line: which account, and whether both checks worked. Do not send the address in chat yet if it is the work one; Claude will tell you where it goes.

## E. If outside devices get Error 404 (the district blocks outsiders)

1. Open the Apps Script page. **Deploy**, **Manage deployments**. Check that "Who has access" says **Anyone** and that the address you tested is this deployment's Web app URL. If it was already Anyone, the district is blocking outsiders. Go on to step 2.
2. Paste the newest script (same as A4 and A5; it adds the signed-in send).
3. **Deploy**, **Manage deployments**, the pencil. Version: **New version**. Who has access: **Anyone within the district**. **Deploy**. The address stays the same.
4. On a **school Chromebook signed in with a district account** (a student test account, or yours), open the Sheet check page, paste the address, press **Send as a signed-in student**. Then try it on your phone or an incognito window: there it should fail.
5. Tell Claude which worked.

## Later

- Each new student: **Rift Runners**, **Make 5 student codes**, and give one code to the student with the game's address.
- If a student's records do not show up, look at the Holding tab: their code may be missing from the Roster (a typo when copying it). Add it to the Roster; new records will then go to the right tabs.
- If a student used "Copy my report" (no internet or the Sheet was blocked): paste their text into the Paste tab, column A, starting at row 2, then **Rift Runners**, **Add pasted reports**.
- To change the script later (Claude sends a new version), follow part F. For the teacher page, follow part G.

## F. Paste a new version of the script (version 2 is in, December 29, 2026)

About 5 minutes, on your work account. The address stays the same, so nothing changes in the game. You can do this any day. It works with the game as it is now and with the new Rift Scan.

1. Open your Sheet, "Rift Runners Teacher Data". Then **Extensions**, **Apps Script**.
2. Open the [new script](https://github.com/jimmaoscott-lang/rift-runners/blob/main/tools/apps-script/report/Code.gs) and press **Copy raw file** (two squares, top right of the code).
3. In Apps Script, click in the code, select all of it (Ctrl and A), delete it, and paste the new one.
4. Press **Save** (the disk icon).
5. Press **Deploy**, then **Manage deployments**, then the pencil. Under Version pick **New version**. Leave everything else as it is. Press **Deploy**.
6. Go back to the Sheet and reload the page. Then **Rift Runners**, **Set up the tabs**. This adds two new headings at the right end of the Scans tab. If Google asks for permission, allow it.
7. Check: open your web app address (it ends in `/exec`) in a browser tab. The line must say `"version":2`.
8. Tell Claude "the Sheet says version 2".

**What is new:** the Rift Seal shows the real tap score ("tap check 1 of 3"). The word "true" stays "true". Each scan group shows as "right of 4". The longer story has its own column. The Missed words tab can grow past 1,000 rows. Rows already in your Sheet stay as they are.

## G. Put the teacher page in your Sheet (December 31, 2026)

About 5 minutes, on your work account. **No new deployment is needed.** The game keeps sending to the same address the whole time.

1. Open your Sheet, "Rift Runners Teacher Data". Then **Extensions**, **Apps Script**.
2. Open the [new script](https://github.com/jimmaoscott-lang/rift-runners/blob/main/tools/apps-script/report/Code.gs) and press **Copy raw file** (two squares, top right of the code).
3. In Apps Script, click in the code, select all of it (Ctrl and A), delete it, and paste the new one.
4. Press **Save** (the disk icon). Leave the Deploy button alone.
5. Go back to the Sheet. On the **Roster** tab, find your own code. In the Note column beside it, type `playtest`. This keeps your play out of the class page.
6. Reload the Sheet page. Wait for the **Rift Runners** menu at the top.
7. Press **Rift Runners**, then **Open the teacher page**. Google asks for permission the first time: pick your account, then **Allow**. If it says "Google hasn't verified this app", press **Advanced**, then **Go to Rift Runners report (unsafe)**, then **Allow**. If the page does not open after that, pick the menu item once more.
8. With only your own play in the Sheet, the class page says "Waiting for the first student." Press the playtest link at the bottom to see your own page.

**Using it:** the page is made fresh each time you open it. Close it with the X and open it again for new numbers. Only people who can open the Sheet can see it. The game's address never shows it.

**If something is wrong:** send Claude a picture of the message. To go back, paste the old script from **Project history** in Apps Script (the clock icon on the left).

## H. Add the Mic on boxes (script version 3, December 31, 2026)

About 5 minutes, on your work account. **This one needs a new version of the deployment,** because the game asks the Sheet a new question. The address stays the same.

1. Open your Sheet, "Rift Runners Teacher Data". Then **Extensions**, **Apps Script**.
2. Open the [new script](https://github.com/jimmaoscott-lang/rift-runners/blob/main/tools/apps-script/report/Code.gs) and press **Copy raw file** (two squares, top right of the code).
3. In Apps Script, click in the code, select all of it (Ctrl and A), delete it, and paste the new one. Press **Save** (the disk icon).
4. Press **Deploy**, then **Manage deployments**, then the pencil. Under Version pick **New version**. Leave everything else as it is. Press **Deploy**.
5. Go back to the Sheet and reload the page. Then **Rift Runners**, **Set up the tabs**. The **Roster** tab gets a new column, "Mic on (tick after a parent signs)", with an empty box beside every code.
6. Tick the box beside **your own playtest code**, or your own mic goes off after the game update.
7. Check: open your web app address (it ends in `/exec`) in a browser tab. The line must say `"version":3`.

**Using it:**
- An empty box means no mic. Tick it only when the signed slip says yes to the mic. Untick it to take the mic away.
- The change reaches a student the next time the game opens or reloads on a computer with internet.
- New codes start with an empty box.
- If a computer cannot reach the Sheet, you can allow the mic there: Settings, Teacher Mode, "Microphone for".
- The game sends only the code. The Sheet answers "on" or "off" and nothing else.

## I. Add the Voice fits tab (script version 4, January 1, 2027)

About 5 minutes, on your work account. Like part H, this needs a **new version** of the deployment. Do it before you run S-601 to S-603.

1. Follow part H, steps 1 to 4, with the [new script](https://github.com/jimmaoscott-lang/rift-runners/blob/main/tools/apps-script/report/Code.gs).
2. Go back to the Sheet and reload the page. Then **Rift Runners**, **Set up the tabs**. A new tab, **Voice fits**, appears. Your Mic on ticks stay.
3. Check: open your web app address (it ends in `/exec`) in a browser tab. The line must say `"version":4`.

**Using it:**
- Each fit a student saves gets one row, in plain words: "sh for ch", with the word it was saved on.
- **Turn off (tick):** the game stops using that fit the next time it opens, and the student cannot save it again. Untick it to give it back.
- **Count in Rift Scan (tick):** tick it when you agree the student really talks that way. Without the tick the fit works in battles, and the Rift Scan grades the word without it.
- The same fit saved again changes only the date. Your ticks stay.
