# HUD: Quest Tracker

> Persistent on-screen quest objectives with progress tracking.

## Context
- **Domain**: 05-Quests
- **Spec Reference**: `05-Quests/20-quest-tracker.md`, `05-Quests/20-quest-tracker-hud.md`
- **Type**: HUD Widget
- **Position**: Top-right corner

## Trigger
- Always visible (can be toggled)
- Toggle: `V` key

## Dimensions
- **Container**: 300px width, variable height (max 400px)
- **Position**: Right: 20px, Top: 80px

## ASCII Wireframe

```
┌──────────────────────────────────────────┐
│  📜 QUEST TRACKER                  [−][⚙]│
├──────────────────────────────────────────┤
│                                          │
│  ★ A KNIFE IN THE DARK           [📍][×]│
│  ─────────────────────────────────────   │
│  ○ Speak with Strider                    │
│  ● Find the Midgewater Marshes     ✓     │
│  ○ Reach Weathertop (2.3 km →)           │
│                                          │
│  THE COUNCIL OF ELROND           [📍][×] │
│  ─────────────────────────────────────   │
│  ○ Attend the council                    │
│  ○ Choose the Fellowship                 │
│     Progress: 4/9 members                │
│                                          │
│  DAILY: Defend the Shire          [📍][×]│
│  ─────────────────────────────────────   │
│  ○ Defeat bandits (12/20)                │
│     [████████████░░░░░░░░] 60%           │
│                                          │
│  ────────────────────────────────────    │
│  Tracked: 3/5                  [+ Quest] │
└──────────────────────────────────────────┘
```

## Structure

```
div.hud-quest-tracker[data-hyui-layer="overlay"]
├── div.tracker-header
│   ├── p.tracker-title → "📜 QUEST TRACKER"
│   ├── button.btn-collapse → "−"
│   └── button.btn-settings → "⚙"
│
├── div.tracker-content
│   └── {{#each trackedQuests}}
│       div.quest-entry[data-quest-id="{{$id}}"][data-priority="{{$priority}}"]
│           ├── div.quest-header
│           │   ├── p.quest-name → "{{$name}}"
│           │   ├── button.btn-waypoint → "📍"
│           │   └── button.btn-untrack → "×"
│           │
│           └── div.quest-objectives
│               └── {{#each objectives}}
│                   div.objective[data-complete="{{$complete}}"]
│                       ├── span.objective-marker → "●" / "○"
│                       ├── p.objective-text → "{{$text}}"
│                       └── {{#if hasProgress}}
│                           progress.objective-progress[value="{{$progress}}"]
│                       {{/if}}
│               {{/each}}
│   {{/each}}
│
└── div.tracker-footer
    ├── p.tracked-count → "Tracked: {{$count}}/{{$max}}"
    └── button.btn-add-quest → "+ Quest"
```

## Components Used

| Component | Count | Purpose |
|-----------|-------|---------|
| `widget-quest-entry` | N (max 5) | Quest cards |
| `c-progress` | N | Objective progress |
| `c-button` | 3+N | Header + per-quest actions |

## Data Bindings

| Variable | Type | Source |
|----------|------|--------|
| `$trackedQuests` | List | QuestService (filtered) |
| `$trackedQuests[].objectives` | List | Quest objectives |
| `$count` | Number | Currently tracked |
| `$max` | Number | Max trackable (5) |

## Interactions

| Element | Event | Action |
|---------|-------|--------|
| Quest entry | Click | Expand/collapse objectives |
| `📍` button | Click | Set waypoint to objective |
| `×` button | Click | Untrack quest |
| `[+ Quest]` | Click | Open quest selector modal |
| `⚙` button | Click | Tracker settings |
| `−` button | Click | Collapse tracker |
| Objective | Hover | Show detailed tooltip |

## States

### Collapsed
- Only header visible
- Quest count badge

### Expanded (Default)
- All tracked quests visible
- Objectives shown

### Quest Complete
- Quest name strikethrough or green
- All objectives checked

### Objective Complete
- Filled circle marker
- Checkmark or strikethrough

### Distance Objective
- Shows distance + arrow direction

## Real-time Updates

- Progress bars animate on update
- New objectives flash briefly
- Completed objectives animate checkmark
- Distance updates every 1-2 seconds

## Styling Notes

- Background: Semi-transparent dark (`#000000(0.7)`)
- Quest priority: Gold star for main quest
- Daily/Weekly badge: Small colored label
- Complete marker: Filled circle (●)
- Incomplete marker: Empty circle (○)
- Progress bar: Thin, embedded in objective
- Waypoint button: Subtle, shows on hover
- Scroll: If > 3 quests, enable scrolling
- Max height: 400px with scroll
