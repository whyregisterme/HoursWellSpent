# Hours Well Spent

Shared-time vignettes for SkyrimNet: NPC-proposed, LLM-written, remembered by everyone there, and
good for a skill.

NPCs propose spending time together, or you plan the hours yourself. Confirm, skip ahead, and SkyrimNet writes how it went:
narrated, remembered, and practised. Go over the ledgers with your steward, spar in the yard, sit up
half the night over wine. The hours pass in a moment and you read how they went, written from who you
both are, where you are and what the NPC has been remembering lately.

## Requirements

- SkyrimNet **0.28.0 (beta 28) or newer**
- PapyrusUtil SE (SkyrimNet already needs it)
- powerofthree's Papyrus Extender
- Optional: **Magelight UI 1.3.0 or newer** (SeverActions installs it too). With it, the proposal and
  the account appear on a proper page that names who and what; without it, as message boxes. The
  **Plan the Hours** power needs it: without Magelight, the power only says so. With **1.11.0 or
  newer**, Hours Well Spent also gets a card in Magelight's mod list (see *The card*).

## Install

Download `HoursWellSpent-<version>.zip` from [Releases](../../releases) and install it with your mod
manager (Vortex or MO2). Enable `HoursWellSpent.esp`. It's ESL-flagged, so it takes no load-order slot.

Updating: replace the old version rather than installing alongside it.

**Game versions:** tested on 1.6.1170. There is no DLL, so the mod itself doesn't depend on the game
version; it runs wherever SkyrimNet, PapyrusUtil and Papyrus Extender do. The plugin uses header
version 1.70, so it loads on SE 1.5.97 as well as AE, without needing BEES.

## Playing

- **The proposal.** When you and an NPC agree to do something together right now, they can fire the
  `SpendTimeTogether` action with what you'll do and for how long (1 to 8 hours; 2 if they don't say).
  With Magelight UI installed, a page names them, quotes the activity and gives the hours. Without it,
  a notification says the same and a message box asks. Either way:
  - **Spend the time** goes ahead.
  - **Change the plan** (page only) opens the planner filled in with their idea: change the activity,
    the hours, who else comes along, or add a Focus. They stay in it. **Back** returns to the proposal.
  - **Not now** declines, and the NPC hears that you put it off.
  - **Not now, quietly** declines without telling the NPC (Escape does the same on the page).
- **Planning the hours yourself.** You know a lesser power, **Plan the Hours**. Cast it and a planner
  page asks:
  - **What:** type anything, or pick an idea (spar in the yard, read by the fire, work at the forge...).
  - **How long:** 1 to 8 hours.
  - **Who:** your followers and the people nearby, as many as you like, or nobody. Alone, the hours are
    yours: the account is remembered, but nobody is told about it.
  - **Focus** (optional): a skill you mean to work on. The account works it into the activity, and the
    practice goes to that skill.

  It can't be used in combat or while hours are already being spent. Escape or Cancel closes it.

  **No magic?** The **End** key opens the same planner, so a run without spells or powers can leave the
  power alone, or drop it entirely (see Console levers).
- **The hours.** The screen fades out, the clock moves on, and it fades back in. It works across
  midnight, the date rolls over as it should.
- **How it went.** SkyrimNet writes a short account (two to four sentences) from both bios, the NPC's
  recent memories, the place, the hour, and any followers who were close by. It's ordinary life, not
  an adventure: no fights, deaths, quests or rewards, and nothing you'd have to undo. You read it on the
  page (or in a box), and it's narrated, so the NPC and anyone present remember it and the NPC can react.
- **Practice.** The account names the one skill those hours practised for you, if any (with a Focus,
  that skill). You gain about
  5% of a level in it per hour, adjusted by your own bonuses (standing stones, perks, other mods), so
  three hours over the books might give Speech around 15%. The page shows what you actually gained,
  with a bar through the level; without Magelight, a notification does.
- **Cooldown.** After the time is spent or declined, the action rests for 90 seconds. It can't fire
  while you or the NPC are in combat, or while time is already being spent.
- If SkyrimNet doesn't answer within 45 seconds, you get a plain one-line account instead, so the hours
  are never blank. (This fallback hasn't come up in testing yet.)

### The card (Magelight UI 1.11.0 or newer)

Press PageUp with no page open and pick **Hours Well Spent** from Magelight's mod list.

- **Plan the next hours…** turns the card into the planner, as the power and the hotkey do.
- **Journal:** the last three accounts, newest first: when and where, who was there, what you did, the
  account itself and any skill it trained. Kept in the save.
- **Settings**, each applied as you pick it:
  - **Planner hotkey:** None, End, Insert, Home or Delete.
  - **Plan the Hours power:** known, or taken away (and kept away).
  - **Proposals and accounts:** on the page, or in message boxes. The planner and the card always use
    the page.
  - **Skill gains:** on, off, or as `HoursWellSpent.ini` says. A choice made here is kept in the save and
    wins over the ini.

## Settings file

`SKSE/Plugins/HoursWellSpent.ini`, read every time a save loads:

- `bSkillGains=0`: the hours never train a skill, and the planner has no Focus. For static skill
  leveling, or any setup where skills should only rise one way. Default `1`. The card's Skill gains
  setting, once picked, wins over it for that save.

An update of the mod replaces this file: keep your own copy in a small mod that wins over it.

## Console levers

- Planner hotkey: `set HWS_PlanKey to <key code>` (a DirectX scan code, e.g. 207 End, 210 Insert,
  199 Home), or `0` for no hotkey. Default 207 (End). Keyboard only: SKSE doesn't see VR controllers.
- No Plan the Hours power: `set HWS_GivePower to 0` takes it away and keeps it away; `1` gives it back.
  Both settings apply as soon as the console closes.
- Proposals and accounts in plain message boxes (say, on a controller): `set HWS_UseMagelight to 0`;
  `1` brings them back to the page. The planner and the card use the page either way.
- The card's Settings change these same three, so either way works.
- Stuck mid-skip (black screen, no controls): `stopquest HWS_Quest`, then `startquest HWS_Quest`.
  Loading a save should also recover, since a skip interrupted by a load is finished with the plain
  account, though that path hasn't been tested in game.

## How it works

| Path | What |
|---|---|
| `scripts/HWS_Main.psc` | The action, the confirm box, the time skip, the account, the practice |
| `scripts/HWS_PlayerAlias.psc` | Passes the load event on, so a skip interrupted by a reload is finished |
| `scripts/HWS_PlanEffect.psc` | The Plan the Hours power's effect: opens the planner |
| `scripts/HWS_UI.psc` | Every Magelight UI call, behind a check that Magelight is installed, new enough and ready |
| `magelight/HoursWellSpent/` | The Magelight page: the proposal, the planner, the account and the card, in Windows' own fonts (nothing bundled), and the card's icon |
| `tools/gen_icon.py` | Draws the card's `icon.png` (a candle, Pillow); no art copied |
| `HoursWellSpent.ini` | The settings file, installed as `SKSE/Plugins/HoursWellSpent.ini` |
| `imports/` | Magelight's Papyrus header, compiled against and never shipped (Magelight installs its own) |
| `spriggit/HoursWellSpent/` | The plugin as Spriggit JSON: one quest with a partner alias, the confirm box, and the Plan the Hours power |
| `layer/whyregister.hours-well-spent/` | The SkyrimNet layer: the `SpendTimeTogether` action and the `hws_scene` prompt that writes the account |

- The account comes from `SendCustomPromptToLLM` with the layer's `hws_scene` prompt. It returns JSON
  (`hws_summary`, `hws_skill`; anything the model wraps around it, such as a code fence, is trimmed
  off). With company, the summary goes out through `DirectNarration`, which is what makes it a shared
  memory; alone, through `RegisterPersistentEvent`, remembered without anyone reacting.
- Nothing is coded to a particular character: names, bios, memories and places all come from
  SkyrimNet at run time.
- Time moves by adding hours to `GameHour`, as the vanilla wait does, behind a fade with controls off.
- Practice uses SKSE's `ActorValueInfo.AddSkillExperience`. That function takes skill *use*, not
  experience: the engine multiplies it by each skill's use rate (One-Handed 6.3, Alchemy 0.75, and so
  on). Measured in game, asking for 5% of a One-Handed level gave 35%. So the amount is divided by the
  skill's use rate first, and the gain is measured before and after; the `[HWS] practise` line in the
  Papyrus log records both.
- Only skills from the prompt's own list can be raised, so a stray reply can't touch anything else.
- The confirm box doesn't name anyone (name tags in message boxes showed up as "[...]" in game); the
  notification just before it says who and what. The Magelight page gets the names as plain text.
- The proposal and the account fall back to the message boxes whenever the page can't be used: Magelight
  missing or older than 1.3.0, another mod holding the cursor, the page failing to load, or
  `HWS_UseMagelight` at 0. Closing the proposal with Escape declines it quietly.
- The card is a Magelight 1.11.0 mod-list entry that hands opening back to the script (`SetLauncherEntry`
  with an open event), so it is only offered when nothing is being spent. The journal is a PapyrusUtil
  string list in the co-save (`HWS_Journal`), three entries at most.

## Building

`build.sh` (Git Bash on Windows) compiles the scripts with Caprica, builds the `.esp` from the
Spriggit source, round-trips it back to JSON to catch dropped fields, and zips the result into
`dist/`. It expects to sit two folders below a tools folder inside the game directory
(`<Skyrim>/Tools/projects/HoursWellSpent`), with Caprica and Spriggit in that tools folder, Python 3
on PATH, and the game's Papyrus sources (vanilla, SKSE, PapyrusUtil, Papyrus Extender, SkyrimNet)
installed. It only reads the game folder.

## Credits

- SkyrimNet by the SkyrimNet team
- PapyrusUtil by exiledviking; Papyrus Extender by powerofthree
- Magelight UI by Severause (MIT); its Papyrus header is in `imports/` for building

## License

MIT. See [LICENSE](LICENSE).
