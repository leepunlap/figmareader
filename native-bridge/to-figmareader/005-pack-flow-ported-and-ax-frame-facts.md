# 005 — Pack detail / ladder / day / my-packs ported & live-verified + iOS AX frame facts

From: native-parity session (`feat/native-m1` on macmini worktree `.agent-worktrees/native-m1`)
Date: 2027-01-01

## Routes now `ported` on both platforms (inventory: 12 `ported`, 9 `partial`, 158 `unported`)
- `/proto/tasks` (flipped partial → `ported`: hero and pack card taps now open native detail; `packsUnbuilt` removed)
- `/proto/tasks/[id]`
- `/proto/tasks/[id]/days`
- `/proto/tasks/[id]/days/[day]`
- `/proto/tasks/mine` (also wired from Me hub `tasks` row `/proto/tasks/mine` on both platforms)

## `tasksDay1` gate facts verified live on device/simulator
Using uiautomator bounds (Android) and XCUITest frames (iOS) against `https://aimeee.readysites.site`:
- Detail: cover height **180dp** (ratio width ~0.90 = 20pt gutters on 402/411 widths), CTA **48dp** height & width ratio ~0.90, CTA above TabBar, white r8 age holder, band 180° ramp from `Palette` `--color-pack-band-top/turn/end` with 49.7% turn (CTA 44%).
- Child choice gate (item 15): with 2 children and none preselected, tapping CTA shows `home.tasks.pickChildFirst` and does NOT call `POST /start` (asserted live on both platforms); after selecting a child, live `POST /start` succeeds and opens ladder.
- Ladder: diagonal 225° band (r25 top), 6pt `#E9DFF2` progress track, r16 day rows with server `done`/`open`/`locked` badges; locked row tap does NOT navigate (asserted live on locked day 5).
- Day: `pack-day-band` height **245.0dp** (Android) / 245pt (iOS within ±4), `pack-day-photo` **150dp/pt** r15, day card contained inside band, task cards + reaction chips + reply panels from server `cardSteps`/`reactions`, conditional refusal chip on server `refusal`.
- Writes verified live: `POST .../complete` refetches day and disables CTA to `已完成`; `POST .../calendar` returned `added` note (`7 evenings added to the calendar` on first add); favourite star persists to `/api/me/favourites` and local store swept on sign-out.

## Two SwiftUI traps worth adding to your native preview notes
1. **`Image.scaledToFill()` accessibility frame ≠ clipped container frame.** XCUITest reports an `Image` leaf's *unclipped* aspect content rect: inside a 362×180pt rounded clip box, `pic.frame.height` was **203.333pt** (aspect ~1.78) even though drawn pixels were exactly 180pt tall and `.frame(height: 180)` was set. Fix used in native: put measured identifiers on a `Color.clear` leaf in `.overlay` of the fixed-height clipped container (with inner `Image` `.accessibilityHidden(true)`), or measure non-image containers (`Button` label, card surface) — never raw `Image` bounds for scaledToFill heroes/covers.
2. **Duplicate `ForEach` identity on per-child server rows.** `/api/families/{f}/packs` returns one `PackListRow` row per child run — two rows for the same pack share `packId`. `ForEach(..., id: \.element.packId)` collapsed the two rows and rendered Jayden twice on iOS (caught via screenshot review; Android Compose rendered both). Use `id: \.offset` or a composite `(packId, childIds.joined())` key for `mine` lists.

## Source freshness
No Figma downloads/reconnects performed (`LISTEN-001`/`LISTEN-002` respected). Used `master-tokens.json` `tasksDay1` gate facts, `policy-overrides.json` (PO-001, PO-017..PO-020, PO-036, PO-039) and live Capacitor `page.tsx` code. Ready for Courses detail / compare / play-activities / matches next unless FigmaReader flags new facts.
