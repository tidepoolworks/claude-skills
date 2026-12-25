---
name: send-to-ipad
description: Ship files from a Mac to an iPad or iPhone (and bring them back), especially layered art files (PSD, TIFF, PNG) for Fresco, Procreate or other iOS art apps. Use whenever the user wants to AirDrop, send, transfer or "get files onto" an iPad/iPhone, or says files keep landing in Photos or lose their layers.
---

# Sending files from the Mac to iPad / iPhone

## The rule that matters

**iOS sends anything it recognizes as an image to Photos when it arrives by AirDrop**:
PSD, TIFF, PNG, JPG, HEIC. Photos flattens layered files, so a PSD loses its layers
and art apps can't open it from there. A ZIP is not an image, so iOS puts it in the
**Files** app instead, and art apps import from Files with layers intact.

So: **never AirDrop a bare layered file. Always send a ZIP.**

## Rule two: a PSD must use RLE or no compression

Adobe Fresco answers **"format not supported"** for a PSD whose layer data is
ZIP-compressed. ZIP is legal in the PSD spec but rare; Photoshop itself writes RLE
(PackBits). This mostly bites PSDs produced by scripts and libraries. Before sending
any PSD that wasn't saved by Photoshop:

- Write layers **and the merged image** with RLE (or raw). Some writers, pytoshop for
  one, leave the merged composite empty; fill it, because simple readers depend on it.
- Validate on the Mac with **`sips -s format png file.psd --out check.png`** (Apple's
  ImageIO, the same family iPadOS uses) and, if ImageMagick is installed,
  **`magick identify file.psd`**. The identify output should show no warnings and one
  entry per layer plus the composite. Compare `check.png` against the intended design.
- pytoshop's compiled `packbits` module often fails to build, and RLE then fails with
  `NameError: packbits`. `scripts/packbits.py` in this skill is a pure-Python
  drop-in; see its docstring for the two lines that install it.

## Steps (Mac to iPad)

1. Gather what the user needs into one clearly named folder: the working files, plus
   any reference images worth having beside the canvas.
2. Zip it with `scripts/zip-for-ipad.sh`, which uses `ditto` to leave out macOS
   resource forks and `._` junk files, then lists the archive so you can confirm it:

   ```bash
   bash scripts/zip-for-ipad.sh "<Folder name>" "<dest>/<Name>.zip" file1.psd file2.png ...
   ```
3. If the destination is inside a git repo, keep the ZIP out of git (it's a derived
   copy): add the pattern to `.gitignore`.
4. Reveal it in Finder (`open -R "<dest>/<Name>.zip"`) so the user can right-click it
   and choose **Share > AirDrop**.
5. Give the user the iPad steps:
   - AirDrop the ZIP. If asked where to save it, choose **Save to Files** (it usually
     lands in Files > Downloads).
   - In Files, **tap the ZIP once** to unzip it into a folder.
   - In the app, import from **Files, not Photos**. In Fresco that's **Import** on
     the home screen; in Procreate, **Import** in the gallery.

## Coming back (iPad to Mac)

- AirDrop from the iPad to the Mac always saves to **~/Downloads**, never Photos, so
  a single file can come back as is. Zipping is optional; it's handy for many files
  (in Files: long-press, then **Compress**).
- Export as **PSD** from the art app so the layers survive; a JPG or PNG export is flat.
- Before replacing anything in a repo: run `git status`, copy the returned file in
  alongside the original rather than over it, and verify its layers by reading it
  back before treating it as the new master.

## Fallbacks if AirDrop misbehaves

- **iCloud Drive:** put the ZIP or folder in iCloud Drive on the Mac; it appears in
  Files > iCloud Drive on the iPad.
- **Adobe Creative Cloud:** for Adobe apps, upload the PSD to Creative Cloud files and
  open it straight from Fresco.

## Honesty

You can't see the iPad. Say what you verified on the Mac (the archive contents, the
layer tree), and say that the iPad side is untested until the user confirms it opened.
