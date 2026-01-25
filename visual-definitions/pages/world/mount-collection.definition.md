# Page: Mount Collection

> Mount gallery, taming status, and mount management.

## Context
- **Domain**: 08-World
- **Spec Reference**: `08-World/09-mount-system.md`
- **Type**: Page
- **Layout**: `layout-sidebar`

## Trigger
- `Shift+M` key (default keybind)
- Character panel → Mounts

## Dimensions
- **Container**: 800px width, 600px height
- **Main Panel**: 65% (mount grid)
- **Sidebar**: 35% (mount details)

## ASCII Wireframe

```
┌────────────────────────────────────────────────────────────────────────────────┐
│░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│
│░░┌──────────────────────────────────────────────────────────────────────────┐░░│
│░░│                            MOUNT COLLECTION                              │░░│
│░░├──────────────────────────────────────────────────────────────────────────┤░░│
│░░│  Owned: 8/45    Active: Shadowfax                     [Summon Current]  │░░│
│░░├───────────────────────────────────────────────┬──────────────────────────┤░░│
│░░│                                               │                          │░░│
│░░│  Filter: [All ▼]  [Owned ▼]  Search: [____]  │   SHADOWFAX              │░░│
│░░│                                               │   ═════════════════      │░░│
│░░│  ┌─────────┐  ┌─────────┐  ┌─────────┐       │                          │░░│
│░░│  │ ★       │  │         │  │         │       │   ┌──────────────────┐   │░░│
│░░│  │ [Horse] │  │ [Pony]  │  │  [Elk]  │       │   │                  │   │░░│
│░░│  │Shadowfax│  │ Bill    │  │Mirkwood │       │   │  [Mount Image]   │   │░░│
│░░│  │ Lvl 40  │  │ Lvl 12  │  │ Lvl 25  │       │   │                  │   │░░│
│░░│  │ ●●●●●   │  │ ●●○○○   │  │ ●●●○○   │       │   └──────────────────┘   │░░│
│░░│  └─────────┘  └─────────┘  └─────────┘       │                          │░░│
│░░│  ┌─────────┐  ┌─────────┐  ┌─────────┐       │   Legendary Horse        │░░│
│░░│  │         │  │         │  │ 🔒      │       │   Level 40 (MAX)         │░░│
│░░│  │ [Warg]  │  │ [Eagle] │  │[Mumakil]│       │                          │░░│
│░░│  │Fanghorn │  │Gwaihir  │  │ Locked  │       │   STATS                  │░░│
│░░│  │ Lvl 18  │  │ Lvl 35  │  │ ????    │       │   ────────               │░░│
│░░│  │ ●●○○○   │  │ ●●●●○   │  │         │       │   Speed: +60%            │░░│
│░░│  └─────────┘  └─────────┘  └─────────┘       │   Stamina: 500           │░░│
│░░│                                               │   Abilities: 3/3         │░░│
│░░│  ┌─────────┐  ┌─────────┐                    │                          │░░│
│░░│  │         │  │ 🔒      │                    │   ABILITIES              │░░│
│░░│  │ [Horse] │  │[Mearas] │                    │   ────────               │░░│
│░░│  │Rohan    │  │ Locked  │                    │   • Sprint               │░░│
│░░│  │ Lvl 30  │  │ Quest   │                    │   • Trample              │░░│
│░░│  │ ●●●●○   │  │         │                    │   • Lord's Call          │░░│
│░░│  └─────────┘  └─────────┘                    │                          │░░│
│░░│                                               │   [Set Active] [Rename]  │░░│
│░░└───────────────────────────────────────────────┴──────────────────────────┘░░│
└────────────────────────────────────────────────────────────────────────────────┘
```

## Structure

```
page-overlay
└── container.mount-collection-page
    ├── container-title
    │   ├── p → "MOUNT COLLECTION"
    │   └── button#btn-summon → "Summon Current"
    └── container-contents
        ├── div.collection-header
        │   ├── p.collection-stats → "Owned: {{$ownedCount}}/{{$totalCount}}"
        │   └── p.active-mount → "Active: {{$activeMountName}}"
        │
        ├── div.collection-main (flex-weight: 65)
        │   ├── div.filter-bar
        │   │   ├── select#filter-type → All, Horses, Flying, Combat
        │   │   ├── select#filter-owned → All, Owned, Not Owned
        │   │   └── input#search-mounts.c-input.search
        │   └── div.mount-grid
        │       └── {{#each mounts}}
        │           widget-mount-card
        │       {{/each}}
        │
        └── div.collection-sidebar (flex-weight: 35)
            └── div.mount-details
                ├── div.mount-preview
                │   └── img.mount-image[src="{{$selected.image}}"]
                ├── div.mount-header
                │   ├── p.mount-name → "{{$selected.name}}"
                │   ├── p.mount-type → "{{$selected.rarity}} {{$selected.type}}"
                │   └── p.mount-level → "Level {{$selected.level}}"
                ├── div.mount-stats
                │   ├── p.section-label → "STATS"
                │   ├── widget-stat-row → Speed
                │   ├── widget-stat-row → Stamina
                │   └── widget-stat-row → Abilities
                ├── div.mount-abilities
                │   ├── p.section-label → "ABILITIES"
                │   └── {{#each selected.abilities}}
                │       p.ability-name → "• {{$name}}"
                │   {{/each}}
                └── div.mount-actions
                    ├── button#btn-set-active → "Set Active"
                    └── button#btn-rename → "Rename"
```

## Components Used

| Component | Count | Purpose |
|-----------|-------|---------|
| `widget-mount-card` | N | Mount grid items |
| `widget-stat-row` | 3 | Stat display |
| `c-dropdown` | 2 | Filters |
| `c-input` | 1 | Search |
| `c-button` | 3 | Actions |

## Mount Card Widget

```
┌─────────────────┐
│ ★ (if active)   │  ← Active indicator
│                 │
│  [Mount Icon]   │  ← 64×64 preview
│                 │
│  Mount Name     │  ← Name (truncate)
│  Lvl XX         │  ← Level
│  ●●●○○          │  ← Bond/XP progress
└─────────────────┘

Locked mounts: Grayed out, lock icon, "????" name
```

## Data Bindings

| Variable | Type | Source |
|----------|------|--------|
| `$mounts` | List | MountService |
| `$ownedCount` | Number | Filtered count |
| `$totalCount` | Number | All discoverable |
| `$activeMountName` | String | Current active |
| `$selected` | Object | Selected mount |
| `$selected.abilities` | List | Mount abilities |

## Interactions

| Element | Event | Action |
|---------|-------|--------|
| Mount card | Click | Select mount |
| Mount card | Double-click | Set active |
| `#btn-summon` | Click | Summon active mount |
| `#btn-set-active` | Click | Set selected as active |
| `#btn-rename` | Click | Open rename modal |
| Filters | Change | Filter grid |

## States

### Not Owned
- Card grayed out
- Lock icon overlay
- Shows acquisition hint

### Owned (Not Active)
- Full color card
- Level and XP visible

### Active Mount
- Star icon in corner
- Highlight border

### Max Level
- "MAX" badge
- XP bar hidden or full

## Styling Notes

- Mount cards: 120px × 140px
- Grid: Wrapping horizontal layout
- Rarity border colors match item rarities
- Flying mounts: Wing icon badge
- Combat mounts: Sword icon badge
- Level progress: 5 dots or mini bar
- Locked overlay: Semi-transparent dark
