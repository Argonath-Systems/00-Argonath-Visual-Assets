# Page: Crafting Station

> Crafting interface with recipe browser and crafting queue.

## Context
- **Domain**: 04-Work-Roles
- **Spec Reference**: `04-Work-Roles/06-resources-crafting-system.md`
- **Type**: Page
- **Layout**: `layout-sidebar`

## Trigger
- Interact with crafting station (Forge, Workbench, etc.)

## Dimensions
- **Container**: 800px width, 600px height
- **Main Panel**: 60% (recipe list)
- **Sidebar**: 40% (recipe details)

## ASCII Wireframe

```
┌────────────────────────────────────────────────────────────────────────────────┐
│░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│
│░░┌──────────────────────────────────────────────────────────────────────────┐░░│
│░░│                        ELVEN FORGE - Rivendell                           │░░│
│░░├──────────────────────────────────────────────────────────────────────────┤░░│
│░░│  Your Skill: Smithing Lvl 35    XP: [████████░░░░] 2,450/3,000           │░░│
│░░├────────────────────────────────────────┬─────────────────────────────────┤░░│
│░░│                                        │                                 │░░│
│░░│  Search: [___________]                 │   MITHRIL LONGSWORD             │░░│
│░░│  Category: [Weapons ▼] [Craftable ▼]   │   ═══════════════════           │░░│
│░░│                                        │                                 │░░│
│░░│  ┌──────────────────────────────────┐  │   ┌──────────────────┐          │░░│
│░░│  │ [■] Mithril Longsword      Lvl 35│  │   │  [Item Preview]  │          │░░│
│░░│  │     ★★★☆☆  Epic                  │  │   └──────────────────┘          │░░│
│░░│  ├──────────────────────────────────┤  │                                 │░░│
│░░│  │ [■] Elven Bow              Lvl 30│  │   Epic Weapon                   │░░│
│░░│  │     ★★★☆☆  Rare                  │  │   Skill Required: 35           │░░│
│░░│  ├──────────────────────────────────┤  │                                 │░░│
│░░│  │ [■] Dwarf-Steel Helm       Lvl 28│  │   MATERIALS                     │░░│
│░░│  │     ★★☆☆☆  Rare       [✓]       │  │   ─────────                     │░░│
│░░│  ├──────────────────────────────────┤  │   [■] Mithril Ingot ×3   ✓     │░░│
│░░│  │ [■] Iron Sword             Lvl 10│  │   [■] Elven Wood ×1      ✓     │░░│
│░░│  │     ★☆☆☆☆  Common     [✓]       │  │   [■] Dragon Leather ×2  ✗     │░░│
│░░│  ├──────────────────────────────────┤  │                                 │░░│
│░░│  │ [■] Copper Dagger          Lvl 1 │  │   OUTPUT STATS                  │░░│
│░░│  │     ☆☆☆☆☆  Common     [✓]       │  │   ────────────                  │░░│
│░░│  └──────────────────────────────────┘  │   +55-65 Physical Damage        │░░│
│░░│                                        │   +15 Critical Rate             │░░│
│░░│                                        │   +10 Agility                   │░░│
│░░│                                        │                                 │░░│
│░░│                                        │   Craft Time: 30 seconds        │░░│
│░░│                                        │                                 │░░│
│░░│                                        │   Qty: [1 ▼]    [Craft]         │░░│
│░░├────────────────────────────────────────┴─────────────────────────────────┤░░│
│░░│  CRAFTING QUEUE: Dwarf-Steel Helm [████░░░░░░] 45%              [Cancel] │░░│
│░░└──────────────────────────────────────────────────────────────────────────┘░░│
└────────────────────────────────────────────────────────────────────────────────┘
```

## Structure

```
page-overlay
└── container.crafting-station-page
    ├── container-title → "{{$stationName}} - {{$location}}"
    └── container-contents
        ├── div.skill-header
        │   ├── p → "Your Skill: {{$professionName}} Lvl {{$level}}"
        │   └── progress.skill-xp[value="{{$xpProgress}}"]
        │
        ├── div.crafting-main (flex-weight: 60)
        │   ├── div.filter-bar
        │   │   ├── input#search-recipes.c-input.search
        │   │   ├── select#filter-category
        │   │   └── select#filter-craftable
        │   └── div.recipe-list
        │       └── {{#each recipes}}
        │           widget-recipe-item
        │       {{/each}}
        │
        ├── div.crafting-sidebar (flex-weight: 40)
        │   └── div.recipe-details
        │       ├── div.recipe-header
        │       │   ├── span.item-icon[data-hyui-item-id="{{$selected.outputId}}"]
        │       │   ├── p.recipe-name → "{{$selected.name}}"
        │       │   └── p.recipe-rarity → "{{$selected.rarity}}"
        │       ├── div.skill-requirement
        │       │   └── p → "Skill Required: {{$selected.skillRequired}}"
        │       ├── div.materials-section
        │       │   ├── p.section-label → "MATERIALS"
        │       │   └── {{#each selected.materials}}
        │       │       widget-ingredient-slot
        │       │   {{/each}}
        │       ├── div.output-stats
        │       │   ├── p.section-label → "OUTPUT STATS"
        │       │   └── {{#each selected.stats}}
        │       │       p.stat-line → "{{$text}}"
        │       │   {{/each}}
        │       ├── div.craft-time
        │       │   └── p → "Craft Time: {{$selected.craftTime}}"
        │       └── div.craft-actions
        │           ├── select#craft-quantity
        │           └── button#btn-craft → "Craft"
        │
        └── div.crafting-queue
            └── {{#if queueItem}}
                ├── p → "CRAFTING QUEUE: {{$queueItem.name}}"
                ├── progress.craft-progress[value="{{$queueItem.progress}}"]
                └── button#btn-cancel-craft → "Cancel"
            {{/if}}
```

## Components Used

| Component | Count | Purpose |
|-----------|-------|---------|
| `widget-recipe-item` | N | Recipe list entries |
| `widget-ingredient-slot` | N | Material requirements |
| `c-item-slot` | 1 | Output preview |
| `c-progress` | 2 | Skill XP, craft progress |
| `c-dropdown` | 3 | Filters, quantity |
| `c-input` | 1 | Search |
| `c-button` | 2 | Craft, Cancel |

## Recipe Item Widget

```
┌─────────────────────────────────────────────┐
│ [■] Recipe Name                    Lvl XX  │
│     ★★★☆☆  Rarity            [✓ Craftable] │
└─────────────────────────────────────────────┘

✓ = Have all materials
No checkmark = Missing materials
Grayed out = Level too low
```

## Ingredient Slot Widget

```
[■] Material Name ×Qty    ✓/✗ (have/missing)
     You have: X
```

## Data Bindings

| Variable | Type | Source |
|----------|------|--------|
| `$stationName` | String | Station type |
| `$location` | String | World location |
| `$professionName` | String | Smithing, Alchemy, etc. |
| `$level` | Number | Current skill level |
| `$xpProgress` | Number | XP percentage |
| `$recipes` | List | Available recipes |
| `$selected` | Object | Selected recipe |
| `$selected.materials` | List | Required materials |
| `$queueItem` | Object | Currently crafting |

## Interactions

| Element | Event | Action |
|---------|-------|--------|
| Recipe item | Click | Select recipe |
| Recipe item | Double-click | Craft if able |
| `#btn-craft` | Click | Start crafting |
| `#btn-cancel-craft` | Click | Cancel current |
| Filters | Change | Filter recipes |

## States

### Craftable
- Recipe fully visible
- Checkmark indicator
- Craft button enabled

### Missing Materials
- Recipe visible, no checkmark
- Missing materials highlighted red
- Craft button disabled

### Level Too Low
- Recipe grayed out
- "Requires Level X" shown
- Craft button disabled

### Crafting In Progress
- Queue bar visible
- Cannot start new craft
- Cancel button visible

## Styling Notes

- Station-themed header (forge = fiery, alchemy = mystic)
- Recipe difficulty: Star rating system
- Materials: Red text if missing
- Craft progress: Animated fill
- Queue: Fixed footer position
- Skill bar: Color matches profession
