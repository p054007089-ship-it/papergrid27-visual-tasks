# Revision Log — NOIR VAULT (`task_16620_playcanvas_stealth`)

- **v0.1 Initial Build (PlayCanvas 2.25.0 MIT offline)**: Built complete architectural stealth atrium with 3 wall-occluded patrol sentinels, decoy coins, hackable relay terminal, triple laser barrier, gold cipher relic, extraction skylight, procedural slate/concrete textures, and Web Audio foley. Fixed PlayCanvas 2.25 read-only `app.scene.fog` getter error on first headless launch (`0` console errors).
- **v0.2 Pixel Audit & Real Gameplay Bug Fixes**:
  - Caught & fixed duplicate `NOIR VAULT` header on title screen (hid HUD chrome cleanly during `mode === 'title'`) and lowered south wall height so extraction skylight stays visible.
  - Added museum glass vitrines with sculpted alabaster & brass torus pieces + warm brass wall sconces framing the north vault; tamed emissive blowout on gold relic and terminal screen.
  - **Caught critical FX leak bug via visual inspection of `02/03/04`**: `clearFx()` destroyed the coin mesh but forgot `f.ring.destroy()`, leaving an orphan yellow acoustic ring across restarts! Fixed cleanly; also synced terminal floor halo ring color to emerald when hacked and hid bottom keybind bar on end screens.
- **v0.3 Automated E2E Verification**: `verify_stealth.py` passed **`9 / 9` checks** (`0` console errors, `5.2 s`).
- **v0.3 First Isolated Blind Review: `72 / 100 REJECT`** (`20 / 18 / 15 / 19`): Caught `04` `ALERT 52%` vs `Alert peaks: 0.` contradiction + un-updated objective text, low figure-ground contrast on dark characters, title/end text overlapping SW extraction skylight & player, flat cyan disc exfil zone, neon green right-wall terminal spill, and simple relic/vitrine silhouettes.
- **v0.4 Full Visual & Logic Overhaul — Second Isolated Blind Review: `89 / 100 PASS`** (`23 / 22 / 22 / 22`, `0` hard defects):
  - Fixed `peakAlert` % tracking & `EXTRACTION COMPLETE` victory HUD; reworded summary copy so zero conflict with `Full alerts` (`Ghost extraction` only when `timesSpotted === 0`).
  - Re-balanced camera into clean bottom dark lockup band (zero overlap on arena/skylight/player) & lifted `[E]` prompt spacing.
  - Upgraded figure-ground: cool cyan-slate infiltrator inside emerald ring vs. steel/amber-shouldered sentinels.
  - Replaced flat exfil disc with dashed radial reticle texture, tamed terminal light spill + built canvas HUD screen, added brass-framed glass vitrines (alabaster obelisk & armillary sphere), and sculpted gyroscopic gold Cipher Relic.
  - Re-verified `verify_stealth.py`: **`9 / 9` passed**, `0` console errors.
- **Remaining Disclosed Minor Notes / `NOT_VERIFIED`**: Acoustic coin wave ring uses a translucent flat disc; terminal hacked green glow on back-facing console is subtle (HUD shows `OFFLINE`); `01` eyebrow sits close to south wall rim; long human free-roam playtesting and external speaker listening remain `NOT_VERIFIED`.
