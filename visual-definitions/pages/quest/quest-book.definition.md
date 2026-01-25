# Page: Quest Book

> Quest journal with categories, active/completed quests, and detailed quest information.

## Context
- **Domain**: 05-Quests
- **Spec Reference**: `05-Quests/SF-11-quest-framework.md`
- **Type**: Page
- **Layout**: `layout-sidebar`

## Trigger
- `J` key (default keybind)
- Quest tracker → "Open Quest Book"

## Dimensions
- **Container**: 750px width, 550px height
- **Main Panel**: 60% (quest list)
- **Sidebar**: 40% (quest details)

## ASCII Wireframe

```
┌────────────────────────────────────────────────────────────────────────────────┐
│░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│
│░░┌──────────────────────────────────────────────────────────────────────────┐░░│
│░░│                              QUEST BOOK                                  │░░│
│░░├──────────────────────────────────────────────────────────────────────────┤░░│
│░░│  [Active (5)]  [Completed (23)]  [Failed (2)]                           │░░│
│░░├───────────────────────────────────────┬──────────────────────────────────┤░░│
│░░│                                       │                                  │░░│
│░░│  ▼ Main Story (2)                     │   A KNIFE IN THE DARK            │░░│
│░░│    ┌────────────────────────────┐     │   ════════════════════           │░░│
│░░│    │ ★ A Knife in the Dark      │     │   Main Story Quest               │░░│
│░░│    │   [████████░░] 80%    📌   │     │                                  │░░│
│░░│    └────────────────────────────┘     │   The Nazgûl are hunting for     │░░│
│░░│    ┌────────────────────────────┐     │   the Ring. You must reach       │░░│
│░░│    │   The Road to Rivendell    │     │   Rivendell before they find     │░░│
│░░│    │   [██░░░░░░░░] 20%         │     │   you.                           │░░│
│░░│    └────────────────────────────┘     │                                  │░░│
│░░│                                       │   OBJECTIVES                     │░░│
│░░│  ▶ Side Quests (2)                    │   ──────────                     │░░│
│░░│                                       │   ✓ Speak with Strider           │░░│
│░░│  ▶ Faction (1)                        │   ✓ Gather supplies (5/5)        │░░│
│░░│                                       │   ○ Reach Weathertop             │░░│
│░░│                                       │   ○ Survive the night            │░░│
│░░│                                       │                                  │░░│
│░░│                                       │   REWARDS                        │░░│
│░░│                                       │   ───────                        │░░│
│░░│                                       │   • 500 XP                       │░░│
│░░│                                       │   • [Ranger's Cloak]             │░░│
│░░│                                       │   • +200 Rivendell Rep           │░░│
│░░│                                       │                                  │░░│
│░░│                                       ├──────────────────────────────────┤░░│
│░░│                                       │  [Unpin]  [Track]  [Abandon]     │░░│
│░░└───────────────────────────────────────┴──────────────────────────────────┘░░│
└────────────────────────────────────────────────────────────────────────────────┘
```

## Structure

```
page-overlay
└── container.quest-book-page
    ├── container-title → "QUEST BOOK"
    └── container-contents
        ├── div.quest-tabs
        │   ├── button.tab.active[data-filter="active"] → "Active ({{$activeCount}})"
        │   ├── button.tab[data-filter="completed"] → "Completed ({{$completedCount}})"
        │   └── button.tab[data-filter="failed"] → "Failed ({{$failedCount}})"
        │
        ├── div.quest-main (flex-weight: 60)
        │   └── div.quest-categories
        │       └── {{#each categories}}
        │           ├── div.category-header[data-expanded="{{$expanded}}"]
        │           │   ├── span.expand-icon → "▼" or "▶"
        │           │   └── p.category-name → "{{$name}} ({{$count}})"
        │           └── div.category-quests
        │               └── {{#each quests}}
        │                   └── widget-quest-entry
        │               {{/each}}
        │       {{/each}}
        │
        └── div.quest-sidebar (flex-weight: 40)
            └── div.quest-details
                ├── div.quest-header
                │   ├── p.quest-title → "{{$selected.title}}"
                │   └── p.quest-category → "{{$selected.category}}"
                │
                ├── div.quest-description
                │   └── p → "{{$selected.description}}"
                │
                ├── div.quest-objectives
                │   ├── p.section-label → "OBJECTIVES"
                │   └── {{#each selected.objectives}}
                │       └── widget-objective-item
                │   {{/each}}
                │
                ├── div.quest-rewards
                │   ├── p.section-label → "REWARDS"
                │   └── widget-quest-rewards
                │
                └── div.quest-actions
                    ├── button#btn-pin → "Pin" / "Unpin"
                    ├── button#btn-track → "Track"
                    └── button#btn-abandon.danger → "Abandon"
```

## Components Used

| Component | Count | Purpose |
|-----------|-------|---------|
| `widget-quest-entry` | N | Quest list item with progress |
| `widget-objective-item` | N | Objective checkbox/text |
| `widget-quest-rewards` | 1 | XP, items, reputation preview |
| `c-button` | 6+ | Tabs, actions |
| `c-progress` | N | Quest progress bars |
| `c-label` | Multiple | Titles, descriptions |

## Data Bindings

| Variable | Type | Source |
|----------|------|--------|
| `$quests` | List | QuestService |
| `$activeCount` | Number | Computed |
| `$completedCount` | Number | Computed |
| `$failedCount` | Number | Computed |
| `$categories` | List | Grouped quests |
| `$selected` | Object | Currently selected quest |
| `$selected.objectives` | List | Quest objectives |
| `$selected.rewards` | Object | XP, items, rep |

## Interactions

| Element | Event | Action |
|---------|-------|--------|
| Tab buttons | Click | Filter quest list |
| Category header | Click | Expand/collapse |
| Quest entry | Click | Select, show details |
| Quest entry 📌 | Click | Toggle pin status |
| `#btn-track` | Click | Focus on quest in tracker |
| `#btn-abandon` | Click | Confirm abandon modal |

## States

### Default
- Active tab selected
- First quest selected (or most recent)

### Empty Category
- Category header shown, no children
- Or hidden entirely

### No Selection
- Sidebar shows "Select a quest"

### Completed Quest
- Progress bar full, green
- Actions: "Track" disabled

### Pinned Quest
- Pin icon highlighted gold
- Shown in tracker HUD

## Quest Entry Widget Format

```
┌──────────────────────────────────────┐
│ [★] Quest Title                   📌 │
│     [████████░░░░] 75%               │
└──────────────────────────────────────┘

★ = Quest type icon (main/side/faction)
📌 = Pinned indicator
Progress bar = Overall objective completion
```

## Styling Notes

- Category headers: Collapsible accordion style
- Main story quests: Gold star icon
- Side quests: Silver star icon
- Faction quests: Faction emblem icon
- Completed objectives: Strikethrough, checkmark
- Pinned indicator: Gold color when active
- Hover on quest entry: `--bg-hover` background
