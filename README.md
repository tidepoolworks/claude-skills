# claude-skills

**AirDrop layered PSDs to your iPad without losing the layers**, plus more small, specific
[Claude Code](https://claude.com/claude-code) skills for creative workflows, packaged as a
plugin marketplace.

## Install

In Claude Code:

```
/plugin marketplace add tidepoolworks/claude-skills
/plugin install send-to-ipad@tidepoolworks
```

Or from a terminal:

```bash
claude plugin marketplace add tidepoolworks/claude-skills
claude plugin install send-to-ipad@tidepoolworks
```

Prefer no plugin system? Copy a skill folder into `~/.claude/skills/`, for example
`plugins/send-to-ipad/skills/send-to-ipad` → `~/.claude/skills/send-to-ipad`.

## Skills

### send-to-ipad

Get layered art files from a Mac onto an iPad (and back) with the layers intact.

**The problem:** AirDrop a PSD, TIFF or PNG to an iPad and iOS files it in **Photos**,
which flattens it. Your layers are gone, and Fresco or Procreate can't import it properly.
Separately, Adobe Fresco rejects PSDs whose layer data is ZIP-compressed with a bare
"format not supported", which is common in PSDs written by scripts and libraries.

**What the skill does:**

- Packs files into a ZIP (via `ditto`, no `._` junk), which iOS routes to **Files**
  instead of Photos, and walks you through unzipping and importing on the iPad.
- Checks generated PSDs on the Mac with `sips` / ImageMagick before you send them.
- Ships a pure-Python PackBits (RLE) encoder, `scripts/packbits.py`, as a drop-in for
  pytoshop's often-broken compiled module, so you can write PSDs Fresco accepts.
- Covers the return trip and fallbacks (iCloud Drive, Creative Cloud).

Just ask Claude things like *"send these PSDs to my iPad"* or *"why do my files keep
landing in Photos?"*

Requires macOS (`packbits.py` also needs numpy). The iPad steps are manual; the skill tells you exactly what to tap.

## License

[MIT](LICENSE)
