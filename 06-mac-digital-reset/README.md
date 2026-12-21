# How to do a digital reset of your Mac with Claude

*Updated Dec 2026*

> **Pasted this link into Claude?** You're in the right place. The full guide Claude follows is [`mac-digital-reset.md`](https://raw.githubusercontent.com/Lily-Tewolde/ai-guides/plan-and-reset-guides/06-mac-digital-reset/mac-digital-reset.md). Claude first checks that it can see your folders, which needs Cowork in the Claude desktop app. Then it looks before it touches anything, and it never deletes a file until you've seen the list and said yes.

I do a full decluttering of my Mac every so often, and this time I let Claude do it. I run a studio that designs and builds apps, so files pile up fast. Claude cleaned up the three places making the biggest mess, and I ended up with over 40 GB free.

My golden rule is understand before you delete. So Claude only clears what's safe to clear, like files your apps make again on their own, or duplicates, and it shows you the list before anything goes. Everything else gets sorted or packed up for a hard drive.

## At a glance

| | |
|---|---|
| **Difficulty** | Easy, no coding |
| **Time** | One sitting, mostly Claude working on its own |
| **You'll end up with** | More free space, a sorted Downloads and Desktop, and big old files packed for a hard drive |
| **Covers** | Caches and installers, Downloads and Desktop, big old projects and footage |

## Start here

Open Cowork in the Claude desktop app and paste this link:

```text
https://github.com/Lily-Tewolde/ai-guides/tree/main/06-mac-digital-reset
```

That's it. Claude reads the [reset file](mac-digital-reset.md), checks it can see your folders, and starts.

**Want to run it again next year?** Download [`mac-digital-reset.md`](mac-digital-reset.md), put it in a folder Cowork can see, then say:

```text
Read the Mac Digital Reset file and reset my Mac.
```

## What you need

- A Mac with the Claude desktop app and Cowork (Claude Code works too). A plain chat can't see your files.
- Your Desktop, Downloads and `Library/Caches` folders connected in Cowork. In the folder picker, press Cmd+Shift+G and type `~/Library/Caches` to find it.
- Any folder with big projects or footage connected too
- An external hard drive, if you want old files packed up (optional)

## Steps

1. **Paste the link** from Start here.
   You're done when Claude tells you which folders it can see.
2. **Let Claude look first.** It checks your free space, your biggest folders, your caches, old installers, duplicates and big old files. It doesn't change anything yet.
   You're done when Claude reports what it found.
3. **Check the safe-to-clear list.** It's things your apps make again on their own, exact duplicates, and installers for apps you already have, each with its size and why it's safe. Untick anything you want to keep, then say yes.
   You're done when Claude has moved them to the Trash.
4. **Let Claude sort Downloads and the Desktop.** It uses my [Desktop Organizer](../01-desktop-organizer/) and your folder map. If you don't have one yet, Claude sets it up with you first.
   You're done when every loose file has a home.
5. **Pack up big old files.** Claude lists old projects and footage you haven't opened in months. If your hard drive is plugged in, it copies them over and checks every copy before asking to remove the originals.
   You're done when they're on the drive, or waiting in a `_FOR_HARD_DRIVE/` folder.
6. **Answer the few questions Claude has.** It only stops to ask about the files it can't decide on, all in one go. Delete, keep or pack.
   You're done when the list is empty.
7. **Empty the Trash yourself.** Look through it first. Deleting is always your call.
   You're done when Claude's before and after free space matches what you see in System Settings, then General, then Storage.

## Tips and watch outs

💡 **Quit apps before their cache gets cleared.** Claude tells you which ones. Some apps, like video editors, have their own "clear cache" button, which is even safer.

💡 **Next time is faster.** Claude saves your answers at the bottom of the file, in My Reset Rules.

⚠️ **Space frees up when you empty the Trash.** Until then, the numbers won't move much.

⚠️ **Packing without a drive doesn't free space yet.** The files only leave your Mac once they're copied to the drive and checked.

⚠️ **iCloud files can look broken.** If your Desktop syncs to iCloud, some files aren't downloaded yet. Claude leaves those alone.

⚠️ **Cowork asks permission to delete when it moves files.** A move is a copy, then removing the original. Nothing gets thrown away without your yes on Claude's list.

---

Something didn't work? [Open an issue](https://github.com/Lily-Tewolde/ai-guides/issues/new?template=something-didnt-work.yml) and tell me what happened.

Made by [Lily Tewolde](https://github.com/Lily-Tewolde). Find me on TikTok at [@lilytewolde](https://www.tiktok.com/@lilytewolde) and on Instagram at [@promptesss](https://www.instagram.com/promptesss).
