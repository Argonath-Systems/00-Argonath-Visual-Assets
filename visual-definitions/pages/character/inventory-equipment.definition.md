# Page: Inventory & Equipment

> Combined inventory management: Equipment slots, bags, weight, currency, and item actions.

## Context
- **Domain**: 09-Character
- **Spec Reference**: `09-Character/16-inventory-system.md`
- **Type**: Page
- **Layout**: `layout-sidebar`

## Trigger
- `I` key (default keybind)
- Character menu → Inventory

## Dimensions
- **Container**: 850px width, 600px height
- **Main Panel**: 65% (equipment + bags)
- **Sidebar**: 35% (selected item details)

## ASCII Wireframe

```
┌────────────────────────────────────────────────────────────────────────────────┐
│░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│
│░░┌──────────────────────────────────────────────────────────────────────────┐░░│
│░░│                            INVENTORY                                     │░░│
│░░├────────────────────────────────────────────────┬─────────────────────────┤░░│
│░░│                                                │                         │░░│
│░░│  EQUIPMENT                      CURRENCY       │   ITEM DETAILS          │░░│
│░░│  ┌─────┬─────┬─────┐           ┌───────────┐  │                         │░░│
│░░│  │Head │Neck │Back │           │ G: 1,234  │  │   [Item Icon]           │░░│
│░░│  ├─────┼─────┼─────┤           │ S: 56     │  │   Mithril Sword         │░░│
│░░│  │Chest│Hands│Ring1│           │ C: 78     │  │   ─────────────         │░░│
│░░│  ├─────┼─────┼─────┤           └───────────┘  │   Epic Weapon           │░░│
│░░│  │Legs │Feet │Ring2│                          │                         │░░│
│░░│  ├─────┼─────┼─────┤   Weight: [████░░] 65%   │   +45 Physical Power    │░░│
│░░│  │Main │ Off │Belt │   67/150 units           │   +12 Critical Rate     │░░│
│░░│  └─────┴─────┴─────┘                          │   +8 Agility            │░░│
│░░│                                                │                         │░░│
│░░│  BACKPACK (48/96 slots)                       │   "Forged in the depths │░░│
│░░│  ┌───┬───┬───┬───┬───┬───┬───┬───┐           │   of Khazad-dûm..."     │░░│
│░░│  │[■]│[■]│[■]│[■]│[■]│[■]│[■]│[■]│           │                         │░░│
│░░│  ├───┼───┼───┼───┼───┼───┼───┼───┤           │   Soulbound             │░░│
│░░│  │[■]│[■]│[■]│[ ]│[ ]│[ ]│[ ]│[ ]│           │   Level Required: 40    │░░│
│░░│  ├───┼───┼───┼───┼───┼───┼───┼───┤           │                         │░░│
│░░│  │[ ]│[ ]│[ ]│[ ]│[ ]│[ ]│[ ]│[ ]│           ├─────────────────────────┤░░│
│░░│  └───┴───┴───┴───┴───┴───┴───┴───┘           │                         │░░│
│░░│    [Bag 1 ▼] [Bag 2 ▼] [Bag 3 ▼] [All ▼]     │  [Equip] [Drop] [Sell]  │░░│
│░░│                                                │                         │░░│
│░░├────────────────────────────────────────────────┴─────────────────────────┤░░│
│░░│  [Sort]  [Search: ___________]  [Filter: All ▼]         [Close]         │░░│
│░░└──────────────────────────────────────────────────────────────────────────┘░░│
└────────────────────────────────────────────────────────────────────────────────┘
```

## Structure

```
page-overlay
└── container.inventory-page
    ├── container-title → "INVENTORY"
    └── container-contents
        ├── div.inventory-main (flex-weight: 65)
        │   │
        │   ├── div.equipment-section
        │   │   ├── div.equipment-header
        │   │   │   └── p.section-title → "EQUIPMENT"
        │   │   └── widget-equipment-grid
        │   │       └── (12 item slots arranged in grid)
        │   │
        │   ├── div.currency-weight-row
        │   │   ├── widget-currency-display
        │   │   │   └── Gold, Silver, Copper values
        │   │   └── div.weight-indicator
        │   │       ├── progress.weight-bar
        │   │       └── p.weight-text → "{{$weight}}/{{$maxWeight}} units"
        │   │
        │   └── div.backpack-section
        │       ├── div.backpack-header
        │       │   └── p.section-title → "BACKPACK ({{$usedSlots}}/{{$totalSlots}})"
        │       ├── widget-item-grid.backpack-grid
        │       │   └── (N item slots, 8 per row)
        │       └── div.bag-tabs
        │           └── (bag filter buttons)
        │
        ├── div.inventory-sidebar (flex-weight: 35)
        │   └── widget-item-tooltip.expanded
        │       ├── div.item-header
        │       │   ├── span.item-icon
        │       │   ├── p.item-name
        │       │   └── p.item-rarity
        │       ├── div.item-stats
        │       │   └── (stat rows)
        │       ├── div.item-description
        │       ├── div.item-meta
        │       │   └── (binding, level req)
        │       └── div.item-actions
        │           └── (action buttons)
        │
        └── div.inventory-footer
            ├── button#btn-sort → "Sort"
            ├── input#search.c-input.search
            ├── select#filter-type
            └── button#btn-close → "Close"
```

## Components Used

| Component | Count | Purpose |
|-----------|-------|---------|
| `widget-equipment-grid` | 1 | 12-slot equipment display |
| `widget-item-grid` | 1 | Backpack item grid |
| `c-item-slot` | 12+96 | Equipment + bag slots |
| `widget-currency-display` | 1 | Gold/Silver/Copper |
| `c-progress` | 1 | Weight indicator |
| `widget-item-tooltip` | 1 | Item details panel |
| `c-button` | 5+ | Actions |
| `c-input` | 1 | Search |
| `c-dropdown` | 2 | Bag select, filter |

## Data Bindings

| Variable | Type | Source |
|----------|------|--------|
| `$equipment` | Map | EquipmentSlots → Item |
| `$bags` | List | Bag items with contents |
| `$allItems` | List | Flattened item list |
| `$selectedItem` | Object | Currently selected |
| `$weight` | Number | Current carry weight |
| `$maxWeight` | Number | Capacity (STR-based) |
| `$currency.gold` | Number | Gold amount |
| `$currency.silver` | Number | Silver amount |
| `$currency.copper` | Number | Copper amount |

## Interactions

| Element | Event | Action |
|---------|-------|--------|
| Item slot | Click | Select item, show details |
| Item slot | Double-click | Equip/Use item |
| Item slot | Right-click | Context menu |
| Item slot | Drag | Start drag for move/equip |
| Drop target | Drop | Move/equip item |
| `#btn-sort` | Click | Auto-sort bags |
| `#search` | Input | Filter visible items |
| `#filter-type` | Change | Filter by item type |
| Action buttons | Click | Equip/Drop/Sell/Use |

## States

### Default
- All items visible
- First item selected (or none)

### Item Selected
- Sidebar shows item details
- Appropriate action buttons visible

### Overweight
- Weight bar red (`--color-danger`)
- Warning text displayed

### Dragging
- Ghost image follows cursor
- Valid drop targets highlighted

### Empty Slot
- Slot shows placeholder icon
- Equipment slots show slot type label

## Styling Notes

- Equipment grid: 4 columns × 3 rows arrangement
- Item slots: 48px × 48px (`--slot-size-md`)
- Rarity border: Color matches rarity
- Weight bar colors: Green (<75%), Yellow (75-90%), Red (>90%)
- Currency icons: Gold coin, Silver coin, Copper coin sprites
- Sidebar darker background for contrast
