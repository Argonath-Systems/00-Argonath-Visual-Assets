# Page: Faction Panel

> Faction reputation standings, rewards, and faction-specific content.

## Context
- **Domain**: 01-Warfare-Factions
- **Spec Reference**: `01-Warfare-Factions/03b-factions-reputation.md`
- **Type**: Page
- **Layout**: `layout-tabbed-page`

## Trigger
- `U` key (default keybind)
- Character panel → Factions

## Dimensions
- **Container**: 700px width, 550px height

## ASCII Wireframe

```
┌────────────────────────────────────────────────────────────────────────────────┐
│░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│
│░░┌──────────────────────────────────────────────────────────────────────────┐░░│
│░░│                              FACTIONS                                    │░░│
│░░├──────────────────────────────────────────────────────────────────────────┤░░│
│░░│  [🏰 Gondor]  [🐴 Rohan]  [🌲 Rivendell]  [⛰ Erebor]  [🔥 Mordor]       │░░│
│░░├──────────────────────────────────────────────────────────────────────────┤░░│
│░░│                                                                          │░░│
│░░│  ┌────────────────────────────────────────────────────────────────────┐  │░░│
│░░│  │  [Gondor Emblem]                                                   │  │░░│
│░░│  │                    KINGDOM OF GONDOR                               │  │░░│
│░░│  │                    "The White City"                                │  │░░│
│░░│  └────────────────────────────────────────────────────────────────────┘  │░░│
│░░│                                                                          │░░│
│░░│  YOUR STANDING                                                           │░░│
│░░│  ════════════════════════════════════════════════════════════════════    │░░│
│░░│  Rank: HONORED                   Progress to Revered:                    │░░│
│░░│  Points: 4,250 / 6,000           [████████████░░░░░░░░] 71%              │░░│
│░░│                                                                          │░░│
│░░│  REPUTATION REWARDS                                                      │░░│
│░░│  ──────────────────────────────────────────────────────────────────────  │░░│
│░░│  ┌─────────────┬─────────────┬─────────────┬─────────────┬────────────┐  │░░│
│░░│  │  NEUTRAL    │  FRIENDLY   │  HONORED ✓  │  REVERED    │  EXALTED   │  │░░│
│░░│  │             │             │             │             │            │  │░░│
│░░│  │ [🔓]Access  │ [🔓]10%    │ [🔓]Mount   │ [🔒]Epic    │ [🔒]Title  │  │░░│
│░░│  │    to Shops │    Discount │    "Steed"  │    Armor    │"of Gondor" │  │░░│
│░░│  └─────────────┴─────────────┴─────────────┴─────────────┴────────────┘  │░░│
│░░│                                                                          │░░│
│░░│  FACTION QUESTS                                        [View All Quests] │░░│
│░░│  ┌────────────────────────────────────────────────────────────────────┐  │░░│
│░░│  │ • Defend Osgiliath (Daily)               +150 Rep   [Track]        │  │░░│
│░░│  │ • Supply Run to Ithilien (Weekly)        +500 Rep   [Track]        │  │░░│
│░░│  └────────────────────────────────────────────────────────────────────┘  │░░│
│░░│                                                                          │░░│
│░░└──────────────────────────────────────────────────────────────────────────┘░░│
└────────────────────────────────────────────────────────────────────────────────┘
```

## Structure

```
page-overlay
└── container.faction-panel-page
    ├── container-title → "FACTIONS"
    └── container-contents
        ├── nav.tabs#faction-tabs
        │   └── {{#each factions}}
        │       button.tab[data-faction="{{$id}}"]
        │           └── "{{$icon}} {{$name}}"
        │   {{/each}}
        │
        └── div.faction-content
            ├── div.faction-header
            │   ├── img.faction-emblem[src="{{$emblem}}"]
            │   ├── p.faction-name → "{{$name}}"
            │   └── p.faction-motto → "{{$motto}}"
            │
            ├── div.standing-section
            │   ├── p.section-title → "YOUR STANDING"
            │   ├── div.standing-info
            │   │   ├── div.standing-rank
            │   │   │   ├── label → "Rank:"
            │   │   │   └── p.rank-name → "{{$rankName}}"
            │   │   └── div.standing-progress
            │   │       ├── label → "Progress to {{$nextRank}}:"
            │   │       └── progress.rep-bar[value="{{$progress}}"]
            │   └── p.points → "Points: {{$points}} / {{$nextThreshold}}"
            │
            ├── div.rewards-section
            │   ├── p.section-title → "REPUTATION REWARDS"
            │   └── div.rewards-track
            │       └── {{#each rewardTiers}}
            │           div.reward-tier[data-unlocked="{{$unlocked}}"]
            │               ├── p.tier-name → "{{$tierName}}"
            │               ├── div.reward-icon
            │               └── p.reward-desc → "{{$rewardDesc}}"
            │       {{/each}}
            │
            └── div.quests-section
                ├── div.section-header
                │   ├── p.section-title → "FACTION QUESTS"
                │   └── button#btn-all-quests → "View All Quests"
                └── div.quest-list
                    └── {{#each availableQuests}}
                        widget-quest-entry.faction-quest
                    {{/each}}
```

## Components Used

| Component | Count | Purpose |
|-----------|-------|---------|
| `c-tab-nav` | 1 | Faction switching |
| `widget-faction-badge` | 1 | Faction header |
| `c-progress` | 1 | Reputation progress |
| `widget-reward-tier` | 5 | Reward track |
| `widget-quest-entry` | N | Faction quests |
| `c-button` | 2+ | View quests, track |

## Data Bindings

| Variable | Type | Source |
|----------|------|--------|
| `$factions` | List | FactionConfig |
| `$selectedFaction` | Object | Current tab |
| `$rankName` | String | Current reputation tier |
| `$points` | Number | Current rep points |
| `$nextRank` | String | Next tier name |
| `$nextThreshold` | Number | Points needed |
| `$progress` | Number | 0-100 percentage |
| `$rewardTiers` | List | Tier rewards |
| `$availableQuests` | List | Faction quests |

## Reputation Tiers

| Tier | Points | Color |
|------|--------|-------|
| Hated | -6000+ | Dark Red |
| Hostile | -3000 to -5999 | Red |
| Unfriendly | -1000 to -2999 | Orange |
| Neutral | -999 to 999 | Gray |
| Friendly | 1000 to 2999 | Light Green |
| Honored | 3000 to 5999 | Green |
| Revered | 6000 to 9999 | Blue |
| Exalted | 10000+ | Gold |

## Interactions

| Element | Event | Action |
|---------|-------|--------|
| Faction tab | Click | Switch faction view |
| Reward tier | Hover | Show reward tooltip |
| Quest [Track] | Click | Pin quest to tracker |
| `#btn-all-quests` | Click | Open faction quest browser |

## States

### Hostile Faction
- Red-tinted UI
- "Attack on Sight" warning
- No quests available

### Neutral Faction
- Default styling
- Basic shop access

### Exalted
- Gold-tinted UI
- All rewards unlocked
- Special title available

## Styling Notes

- Faction tabs: Icon + name, colored by faction
- Emblem: 80px, centered in header
- Reputation bar: Colored by current tier
- Reward track: Horizontal, locked items grayed
- Locked icon: Padlock overlay
- Unlocked: Checkmark or glow effect
- Quest entries: Compact, +Rep badge visible
