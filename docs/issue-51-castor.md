# Issue 51 — Castor addition and battle-copy diagnosis

29 November 2026. Upstream issue: https://github.com/Antiadvocate/fefw-editor/issues/51
Investigated against upstream v1.4.1, f80f29a4b421285529ac9f9c4d17fe8d488a2812.

## Findings

Castor remained absent from the 67-entry production catalogue. The original
generator's ordinary candidate filter admitted serials 1–99; his base Person
row has serial zero. The N1 experimental profile had passed the player's Leda
Chapter 9 deployment check after replacing its unusable Halberd with Chosen
Lance, but this profile was never promoted into the production catalogue.
His own ranks do not meet the Halberd's axe requirement; retain his ranks.

The issue also reports the copy-in error Source identity/equipment layout is
unknown. copy_in calls core.gear, which uses a tail-based equipment reader;
our guarded pool reader separately walks the battle-state object. The earlier
N1 free-time record is readable by core.gear, while its returned mid-battle
record returns None and would produce the same error. The reporter's exact
Cai guest save was not supplied, so that instance is not independently verified.
Do not bypass the guard or import battle-state bytes into free-time records.
Supporting exact guest-stat copying would require the reporter's source save
and a tested conversion of its battle-specific state.

## Fix

Explicitly admit only PID_カストール as an accepted serial-zero profile. Use
his own Guardian class, 25 stored HP, level-one ranks and no mount/battalion;
replace Halberd with tested Chosen Lance. Existing 67 profiles are unchanged.
Six recovered Person variants are canonical aliases for duplicate checking.
Flag labels distinguish alternate scenario records from the unverified legacy
English PID_Castor spelling. All original flag names/hashes are unchanged.
The preview states that Leda Chapter 9 passed; other contexts are untested.
This is editor addition, not a claim of natural story recruitment.

## Validation

346 archived tests against the clean product source: 284 passed, 62 optional
skips, including six GUI tests and game-table catalogue reproduction. Added
regressions cover Castor's accepted profile, unchanged party/unrelated blocks,
canonical and scenario-alias duplicate refusal, and free-time copy number
allocation. The prior private test inputs/returns validate their containers;
the returned Castor carries Chosen Lance and Halberd. No new in-game test is
claimed. Research/tests/private save files are excluded from the product branch.

Product branch: fix/castor-add-unit. Research branch: feature/castor-research.
Main and upstream issue are not changed by this investigation.
