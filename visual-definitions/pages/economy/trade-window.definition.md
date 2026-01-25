# Page: Trade Window

> Direct player-to-player trade interface.

## Context
- **Domain**: 02-Economy
- **Spec Reference**: `02-Economy/10-marketplace-system.md`
- **Type**: Page (Modal-like)
- **Layout**: `layout-split-panel`

## Trigger
- Right-click player → Trade
- Command `/trade <player>`
- Trade request accepted

## Dimensions
- **Container**: 600px width, 450px height

## ASCII Wireframe

```
┌────────────────────────────────────────────────────────────────────────────────┐
│░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│
│░░┌──────────────────────────────────────────────────────────────────────────┐░░│
│░░│                          TRADE WITH ARAGORN                              │░░│
│░░├──────────────────────────────────────────────────────────────────────────┤░░│
│░░│                                                                          │░░│
│░░│  YOUR OFFER                       │   THEIR OFFER                        │░░│
│░░│  ════════════                     │   ════════════                       │░░│
│░░│                                   │                                      │░░│
│░░│  ┌───┬───┬───┬───┬───┬───┐       │   ┌───┬───┬───┬───┬───┬───┐         │░░│
│░░│  │[■]│[■]│[ ]│[ ]│[ ]│[ ]│       │   │[■]│[ ]│[ ]│[ ]│[ ]│[ ]│         │░░│
│░░│  ├───┼───┼───┼───┼───┼───┤       │   ├───┼───┼───┼───┼───┼───┤         │░░│
│░░│  │[ ]│[ ]│[ ]│[ ]│[ ]│[ ]│       │   │[ ]│[ ]│[ ]│[ ]│[ ]│[ ]│         │░░│
│░░│  ├───┼───┼───┼───┼───┼───┤       │   ├───┼───┼───┼───┼───┼───┤         │░░│
│░░│  │[ ]│[ ]│[ ]│[ ]│[ ]│[ ]│       │   │[ ]│[ ]│[ ]│[ ]│[ ]│[ ]│         │░░│
│░░│  └───┴───┴───┴───┴───┴───┘       │   └───┴───┴───┴───┴───┴───┘         │░░│
│░░│                                   │                                      │░░│
│░░│  Gold: [______] (Max: 1,234)      │   Gold: 150g                         │░░│
│░░│                                   │                                      │░░│
│░░│  ─────────────────────────────────│───────────────────────────────────── │░░│
│░░│                                   │                                      │░░│
│░░│  Status: Ready                    │   Status: Waiting...                 │░░│
│░░│  [🔒 LOCKED]                      │   [    ]                             │░░│
│░░│                                   │                                      │░░│
│░░├──────────────────────────────────────────────────────────────────────────┤░░│
│░░│                                                                          │░░│
│░░│  ⚠ Trade value difference: You give 200g more                           │░░│
│░░│                                                                          │░░│
│░░│       [Cancel Trade]                              [Accept Trade]         │░░│
│░░└──────────────────────────────────────────────────────────────────────────┘░░│
└────────────────────────────────────────────────────────────────────────────────┘
```

## Structure

```
page-overlay
└── container.trade-window
    ├── container-title → "TRADE WITH {{$partnerName}}"
    └── container-contents
        ├── div.trade-panels.layout-split-panel
        │   │
        │   ├── div.trade-panel.your-offer
        │   │   ├── p.panel-title → "YOUR OFFER"
        │   │   ├── widget-item-grid.trade-grid#your-items
        │   │   │   data-slots="18"
        │   │   │   data-draggable="true"
        │   │   ├── div.gold-input
        │   │   │   ├── label → "Gold:"
        │   │   │   ├── input#your-gold[type="number"]
        │   │   │   └── p.gold-max → "(Max: {{$yourMaxGold}})"
        │   │   └── div.lock-status
        │   │       ├── p.status → "Status: {{$yourStatus}}"
        │   │       └── button#btn-lock → "🔒 Lock" / "Locked"
        │   │
        │   ├── div.trade-divider
        │   │
        │   └── div.trade-panel.their-offer
        │       ├── p.panel-title → "THEIR OFFER"
        │       ├── widget-item-grid.trade-grid#their-items
        │       │   data-slots="18"
        │       │   data-readonly="true"
        │       ├── div.gold-display
        │       │   └── p → "Gold: {{$theirGold}}"
        │       └── div.lock-status
        │           └── p.status → "Status: {{$theirStatus}}"
        │
        ├── div.trade-warning (if value imbalance)
        │   └── p.warning → "⚠ Trade value difference: {{$valueDiff}}"
        │
        └── div.trade-actions
            ├── button#btn-cancel.c-button.danger → "Cancel Trade"
            └── button#btn-accept.c-button.primary → "Accept Trade"
```

## Components Used

| Component | Count | Purpose |
|-----------|-------|---------|
| `widget-item-grid` | 2 | Your/their items |
| `c-item-slot` | 36 | Trade slots (18 × 2) |
| `c-input` | 1 | Gold input |
| `c-button` | 3 | Lock, Cancel, Accept |
| `c-label` | Multiple | Status, labels |

## Data Bindings

| Variable | Type | Source |
|----------|------|--------|
| `$partnerName` | String | Trade partner |
| `$yourItems` | List | Your offered items |
| `$theirItems` | List | Their offered items |
| `$yourGold` | Number | Your gold offer |
| `$theirGold` | Number | Their gold offer |
| `$yourMaxGold` | Number | Your total gold |
| `$yourStatus` | String | Ready/Locked |
| `$theirStatus` | String | Waiting/Locked |
| `$valueDiff` | String | Trade imbalance warning |

## Interactions

| Element | Event | Action |
|---------|-------|--------|
| Your slots | Drag from inventory | Add item to trade |
| Your slots | Drag out | Remove item from trade |
| Your slots | Right-click | Remove item |
| `#your-gold` | Change | Update gold offer |
| `#btn-lock` | Click | Lock your offer |
| `#btn-cancel` | Click | Cancel trade |
| `#btn-accept` | Click | Accept (when both locked) |

## Trade Flow

```
1. Both players have empty trade windows
2. Players add items and gold to their offer
3. Player clicks [Lock] when satisfied
4. When BOTH locked, [Accept] becomes available
5. Either player modifying unlocks both
6. Both click [Accept] to complete trade
```

## States

### Initial
- Empty slots on both sides
- Status: "Waiting..."

### Modifying
- Can drag items in/out
- Can adjust gold
- Status: "Modifying..."

### Locked (You)
- Your slots become read-only
- Lock button shows locked state
- Status: "Locked"

### Both Locked
- Accept button enabled
- Both sides show "Ready"

### Trade Complete
- Success notification
- Window closes

### Trade Cancelled
- Notification
- Window closes
- Items returned

## Styling Notes

- Split panel: 50/50 with vertical divider
- Item slots: 48px, 6×3 grid per side
- Your panel: Slightly lighter background
- Their panel: Read-only, no hover states
- Locked state: Lock icon visible, slots grayed
- Warning: Yellow background, alert styling
- Gold input: Number field with max validation
