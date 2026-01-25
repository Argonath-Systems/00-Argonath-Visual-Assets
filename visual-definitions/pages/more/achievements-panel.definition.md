# Page: Achievements Panel

> Achievement browser with categories, progress tracking, and rewards.

## Context
- **Domain**: Progression / Collections
- **Spec Reference**: Character progression system
- **Type**: Page (embedded in Main Character Panel → More)
- **Layout**: `layout-sidebar`

## Trigger
- Main Character Panel → More → Achievements
- Or direct keybind if configured

## Dimensions
- **Container**: Fills tab content area (~850px × 600px)
- **Main Panel**: 65% (achievement list)
- **Sidebar**: 35% (achievement details)

## ASCII Wireframe

```
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                                                                                        │
│  ACHIEVEMENTS                                           Points: 2,450 / 10,000         │
│  ═══════════════════════════════════════════════════════════════════════════════       │
│                                                                                        │
│  ┌──────────────────────────────────────────────────────────────────────────────────┐ │
│  │ [All] [Quests] [Combat] [Exploration] [Social] [Crafting] [PvP] [Collections]   │ │
│  └──────────────────────────────────────────────────────────────────────────────────┘ │
│                                                                                        │
│  Filter: [All ▼]  Progress: [In Progress ▼]  Search: [____________]                  │
│                                                                                        │
├───────────────────────────────────────────────────────┬────────────────────────────────┤
│                                                       │                                │
│  QUESTS (45/120)                              [▼]    │  🏆 RING-BEARER                │
│  ─────────────────────────────────────────────────   │  ════════════════════          │
│                                                       │                                │
│  ┌─────────────────────────────────────────────────┐ │  ┌────────────────────────┐   │
│  │ 🏆 Ring-Bearer                         100 pts  │ │  │                        │   │
│  │    Complete the main storyline                  │ │  │   [Achievement Icon]   │   │
│  │    [██████████████████░░] 85%           ★★★    │ │  │                        │   │
│  ├─────────────────────────────────────────────────┤ │  └────────────────────────┘   │
│  │ ✓ First Steps                           10 pts  │ │                                │
│  │    Complete your first quest             ✓      │ │  "Complete the main            │
│  ├─────────────────────────────────────────────────┤ │   storyline and destroy        │
│  │ 🔒 Destroyer of Evil                   500 pts  │ │   the One Ring."               │
│  │    Defeat Sauron                                │ │                                │
│  │    [Hidden until unlocked]              ★★★★★  │ │  Progress: 85%                 │
│  └─────────────────────────────────────────────────┘ │  [██████████████████░░]        │
│                                                       │                                │
│  COMBAT (28/80)                               [▶]    │  Objectives:                   │
│  ─────────────────────────────────────────────────   │  ✓ Complete Vol. I             │
│                                                       │  ✓ Complete Vol. II            │
│  EXPLORATION (67/150)                         [▶]    │  ○ Complete Vol. III (60%)     │
│  ─────────────────────────────────────────────────   │  ○ Destroy the Ring            │
│                                                       │                                │
│                                                       │  REWARDS                       │
│                                                       │  ─────────────                 │
│                                                       │  [■] Title: Ring-Bearer        │
│                                                       │  [■] Mount: Great Eagle        │
│                                                       │  💰 500g                        │
│                                                       │                                │
└───────────────────────────────────────────────────────┴────────────────────────────────┘
```

## Categories

| Category | Icon | Description |
|----------|------|-------------|
| All | 📋 | All achievements |
| Quests | 📜 | Story and quest completion |
| Combat | ⚔️ | Kills, bosses, PvP victories |
| Exploration | 🗺️ | Discovered locations, travel |
| Social | 👥 | Guild, friends, groups |
| Crafting | ⚒️ | Professions, recipes |
| PvP | 🏴 | Battlegrounds, arena |
| Collections | 📚 | Mounts, pets, cosmetics |

## Achievement States

| State | Icon | Display |
|-------|------|---------|
| Locked | 🔒 | Grayed, requirements hidden |
| In Progress | 🏆 | Progress bar visible |
| Complete | ✓ | Green checkmark, date shown |
| Secret | ❓ | Hidden until unlocked |

## Difficulty/Rarity Stars

| Stars | Meaning | Points Range |
|-------|---------|--------------|
| ★☆☆☆☆ | Common | 5-10 pts |
| ★★☆☆☆ | Uncommon | 15-25 pts |
| ★★★☆☆ | Rare | 50-100 pts |
| ★★★★☆ | Epic | 150-250 pts |
| ★★★★★ | Legendary | 500+ pts |

## Structure

```
div.achievements-panel
├── div.panel-header
│   ├── p.panel-title → "ACHIEVEMENTS"
│   └── p.total-points → "Points: {{$earnedPoints}} / {{$totalPoints}}"
│
├── nav.tabs.category-tabs
│   ├── button.tab[data-cat="all"] → "All"
│   ├── button.tab[data-cat="quests"] → "Quests"
│   ├── button.tab[data-cat="combat"] → "Combat"
│   └── ...
│
├── div.filter-bar
│   ├── select#filter-status → All, In Progress, Complete, Locked
│   ├── select#filter-rarity → All, Common, Rare, Epic, Legendary
│   └── input#search-achievements
│
├── div.achievement-main (flex-weight: 65)
│   └── div.category-groups
│       └── {{#each categories}}
│           div.category-group[data-cat="{{$id}}"]
│               ├── div.category-header
│               │   ├── p.cat-name → "{{$name}}"
│               │   ├── p.cat-progress → "({{$earned}}/{{$total}})"
│               │   └── button.collapse-btn → "▼/▶"
│               └── div.achievement-list
│                   └── {{#each achievements}}
│                       widget-achievement-row
│                   {{/each}}
│       {{/each}}
│
└── div.achievement-sidebar (flex-weight: 35)
    └── div.achievement-details
        ├── div.achievement-icon-large
        │   └── img[src="{{$selected.icon}}"]
        ├── p.achievement-name → "{{$selected.name}}"
        ├── p.achievement-description → "{{$selected.description}}"
        ├── div.achievement-progress
        │   ├── p → "Progress: {{$selected.percent}}%"
        │   └── progress[value="{{$selected.percent}}"]
        ├── div.achievement-objectives
        │   └── {{#each selected.objectives}}
        │       div.objective[data-complete="{{$complete}}"]
        │           ├── span → "{{$complete ? '✓' : '○'}}"
        │           └── p → "{{$text}}"
        │   {{/each}}
        └── div.achievement-rewards
            ├── p.section-label → "REWARDS"
            └── div.reward-list
                └── {{#each selected.rewards}}
                    widget-reward-item
                {{/each}}
```

## Achievement Row Widget

```
┌──────────────────────────────────────────────────────────────────┐
│ [Icon] Achievement Name                              Points     │
│        Short description text                                   │
│        [████████████░░░░░░░░] 60%                    ★★★☆☆     │
└──────────────────────────────────────────────────────────────────┘
```

## Data Bindings

| Variable | Type | Source |
|----------|------|--------|
| `$earnedPoints` | Number | Total earned |
| `$totalPoints` | Number | Maximum possible |
| `$categories` | List | Achievement categories |
| `$achievements` | List | Filtered achievements |
| `$selected` | Object | Selected achievement |
| `$selected.objectives` | List | Sub-objectives |
| `$selected.rewards` | List | Unlocked rewards |

## Interactions

| Element | Event | Action |
|---------|-------|--------|
| Category tab | Click | Filter to category |
| Category header | Click | Expand/collapse |
| Achievement row | Click | Select, show details |
| Achievement row | Hover | Quick tooltip |
| Filters | Change | Filter list |
| Search | Input | Search achievements |

## Reward Types

| Type | Display |
|------|---------|
| Title | "Title: [Name]" |
| Mount | Mount icon + name |
| Pet | Pet icon + name |
| Item | Item tooltip |
| Currency | Gold icon + amount |
| Achievement Points | Point value |

## Styling Notes

- Category sections: Collapsible accordions
- Progress bars: Color based on % (red→yellow→green)
- Completed: Green background, checkmark
- Locked: Gray, lock icon, blurred icon
- Secret: Question mark icon
- Rarity stars: Gold color, filled vs empty
- Points: Right-aligned, bold
- Selected row: Gold border highlight
- Reward icons: 32px with tooltips
