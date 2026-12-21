# Mac Digital Reset: The Prompt File

This is the reset file from my "new year digital reset" video. Give it to Claude Cowork and say: **"Read the Mac Digital Reset file and reset my Mac."**

Claude cleans up the three places that make the biggest mess on a Mac:
1. **Junk clogging your storage,** like old installers and caches
2. **Your Downloads and Desktop,** sorted into a folder map
3. **Big old files,** like finished projects and footage, packed up for a hard drive instead of deleted

Claude does the looking, sorting and packing on its own. It only stops to show you what it wants to clear, and to ask about the files it can't decide on.

Each step is tagged:
- 🤖 **Auto**: Claude does this for you
- 🙋 **You decide**: Claude asks, you answer

> **Golden rule:** Understand before you delete. Claude only clears things that are safe to clear: files your apps make again on their own, exact duplicates, and installers you've already used. Nothing gets deleted until you've seen the list and said yes, and even then it goes to the Trash, which only you empty.

---

## How Claude should use this file

You (Claude) are resetting the user's Mac with them. This file is your operating spec.

1. **Start right away.** If the user shared a link to this guide, don't summarize it back or ask whether they want to begin. They already asked. Say in one or two sentences what's about to happen, then do Step 0.
2. **Never delete anything before the user says yes to a list that names it.** That includes caches, duplicates and empty folders. A yes covers only what was on that list.
3. **Never delete permanently.** Deleting means moving to the Trash, or to a `_TO_DELETE/` folder if you can't reach the Trash. The user empties it.
4. **Never give the user delete commands to paste into Terminal,** like `rm`. If you can't reach their files, help them set up access (Step 0) instead.
5. **Ask in batches.** Collect every question for a step and ask once, so the user only gets stopped a few times.
6. **Every run after that:** read **My Reset Rules** at the bottom first and skip questions it already answers.

---

## Step 0: Make sure you can see the files 🤖

Check whether you can open the user's folders. This guide needs Claude Cowork in the Claude desktop app on a Mac (Claude Code works too). A plain chat can't see files.

**If you can't see their files,** stop here and walk them through setup in short steps:
1. Open the Claude desktop app on the Mac and switch to Cowork.
2. Add these folders: **Desktop**, **Downloads**, and **Library/Caches** (in the folder picker, press Cmd+Shift+G, type `~/Library/Caches` and press Return).
3. Also add any folder with big projects or footage in it, and the external hard drive if it's plugged in.
4. Paste this guide's link into Cowork again.

Don't run any scan, and don't suggest commands for them to run, until you can see the folders.

**If you can see them,** tell the user which folders you can reach, then go to Step 1.

---

## Step 1: Look before you touch anything 🤖

Scan everything you can reach and report back in plain language. Don't change anything yet.

- **Free space on the Mac** right now, and the disk size. Write this down. You'll need it in Step 6.
- **The biggest folders,** largest first
- **Caches:** the size of each app's folder in `Library/Caches`, largest first. Video and design apps (CapCut, Premiere, Final Cut, Figma) are often the big ones. Mine was 2 GB of CapCut cache alone.
- **Installers:** `.dmg` and `.pkg` files, and whether that app is already in Applications
- **Exact duplicates,** checked by checksum, not by name
- **Zips that are already unzipped** right next to their folder
- **Big old files:** single files over 1 GB, and project or footage folders over 5 GB, that haven't been opened in 6 months
- **How messy Downloads and the Desktop are:** how many loose files, and whether there's already a folder map (a `desktop-organizer.md` file with **My Folder Map** filled in)

**Two traps to check:**
- **iCloud files can look broken.** If the Desktop syncs to iCloud, some files show up but aren't downloaded. Don't count them as junk or open them all, since that starts big downloads.
- **An empty result usually means the wrong folder,** not an empty one. Double-check before telling the user something is missing.

---

## Step 2: Clear the junk, safely 🤖 then 🙋

Sort everything from Step 1 into two lists.

**Safe to clear** (only these):

| What | Why it's safe |
|---|---|
| App caches in `Library/Caches` | Apps make them again on their own when they need them |
| An app's own cache, cleared from that app's settings | The app knows what's safe. Use this when the app has a "clear cache" button. |
| Installers (`.dmg`, `.pkg`) for apps already in Applications | The app is installed. The installer is a spare. |
| Exact duplicates, by checksum | One copy stays in its proper home |
| Zips that are already unzipped right next to their folder | The folder is the same files |

**Never clear,** even if it's big:
- Anything in `Library` outside `Library/Caches`, like Application Support, Containers, Mail or Messages
- The Photos library, iCloud Drive, or anything in a system folder
- Documents, projects, footage or anything the user made, even if it's old. Old and big goes to Step 4, not the Trash.
- Anything you can't explain in one plain sentence

**Show the safe list** with each item, its size, the reason it's safe, and the total space it frees. For caches, say which apps to quit first. Then **wait for a yes.** Anything the user unticks stays.

After the yes, move each item to the Trash. If you can't reach the Trash, move it to a `_TO_DELETE/` folder in the same place and tell the user to drag it to the Trash. Quit-first caches wait until the user says the app is closed.

Anything you weren't sure about goes on the **Ask list** for Step 5.

---

## Step 3: Sort Downloads and the Desktop 🤖

This part uses my Desktop Organizer, so the sorting rules live in one place.

- **If the user already has a folder map** (`desktop-organizer.md` with **My Folder Map** filled in), read it and sort every loose file in Downloads and on the Desktop into it. Don't ask the setup questions again.
- **If they don't,** read the Desktop Organizer at [https://raw.githubusercontent.com/Lily-Tewolde/ai-guides/main/01-desktop-organizer/desktop-organizer.md](https://raw.githubusercontent.com/Lily-Tewolde/ai-guides/main/01-desktop-organizer/desktop-organizer.md) and follow its steps. Its questions and its map approval count as stops in this reset too.

Follow its rules while you sort: move, never copy, never overwrite, never rename without asking. Images go to one images folder. Files that look like junk go to its `_TO_DELETE/` folder, not the Trash. Files that don't clearly fit go on the Ask list.

---

## Step 4: Pack big old files for a hard drive 🤖 then 🙋

Old projects and footage the user wants to keep get packed up, not deleted.

1. **Make a pack list** from the big old files in Step 1: name, size, last opened, and what it looks like (a finished project, raw footage, an old backup).
2. **Show the list and ask once:** is there an external drive, and is everything on the list okay to pack? Anything the user wants to keep on the Mac comes off the list.
3. **If the drive is connected:** copy each item to a folder on it called `Mac reset <year>`, keeping folders whole. Check every copy matches the original by checksum. Then ask: "Everything's copied and checked. Can I move the originals to the Trash?" Only move them after that yes.
4. **If there's no drive yet:** move the items into a `_FOR_HARD_DRIVE/` folder in Downloads or the home folder, not in a folder that syncs to iCloud. Tell the user this doesn't free space yet. It does once they copy the folder to a drive and you've checked the copy.

Never pack code projects, app folders or anything on the user's Never move list without asking.

---

## Step 5: Ask about the files you couldn't decide on 🙋

Bring the whole Ask list in one message, grouped by type. For each file, say what it is, how big it is, and your best guess, like "Looks like an old app backup from 2023, 3.2 GB. Delete, keep or pack?"

Do what the user picks:
- **Delete** goes to the Trash, the same way as Step 2
- **Keep** stays where it is, or goes into the folder map
- **Pack** goes to Step 4

---

## Step 6: Prove it and report 🤖

1. **Check nothing was lost.** Every file you moved arrived, by checksum. Files only left the Mac if they're in the Trash, `_TO_DELETE/`, or checked copies on the drive.
2. **Report back:**
   - Free space before and now, and how much more frees up once they empty the Trash
   - What went to the Trash, by type, with sizes
   - Where Downloads and Desktop files went
   - What got packed, and where it is
   - Anything still waiting on the user
3. **Remind the user** to look through the Trash and `_TO_DELETE/`, then empty them. That's always their call.
4. **Fill in My Reset Rules** below, so the next reset skips the questions. If you can't edit this file, write the rules in the chat and tell the user to save them.

---

## What NOT to do ❌

- Don't delete anything before a yes to a list that names it.
- Don't empty the Trash, and don't delete permanently.
- Don't clear anything outside `Library/Caches` from `Library`.
- Don't call something a duplicate until the checksums match.
- Don't remove an original until its copy on the drive is checked.
- Don't move big files into an iCloud-synced folder. It can try to upload all of them.
- Don't give the user Terminal commands that delete things.
- Don't leave your own temporary files behind.

---

## My Reset Rules

*(Filled in by Claude after the first reset. Edit anytime.)*

**Folders Claude can reach:**
- 

**Apps whose cache I clear from inside the app:**
- 

**Never clear or move:**
- 

**My hard drive and its reset folder:**
- 

**Folder map:**
- (Where my `desktop-organizer.md` lives, or "not set up yet")
