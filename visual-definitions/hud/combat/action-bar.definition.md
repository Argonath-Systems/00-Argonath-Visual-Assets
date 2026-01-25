# HUD: Action Bar

> Primary ability bar with hotkey slots.

## Context
- **Domain**: 07-Combat
- **Spec Reference**: `07-Combat/SM-10-secondary-toolbar.md`
- **Type**: HUD Widget
- **Position**: Bottom-center

## Trigger
- Always visible in gameplay

## Dimensions
- **Container**: ~600px width (12 slots × 48px + spacing)
- **Position**: Centered horizontally, Bottom: 20px

## ASCII Wireframe

```
                                                                              
              ┌────────────────────────────────────────────────────────────────┐
              │                        ACTION BAR                              │
              ├────────────────────────────────────────────────────────────────┤
              │                                                                │
              │  ┌────┐ ┌────┐ ┌────┐ ┌────┐ ┌────┐ ┌────┐ ┌────┐ ┌────┐     │
              │  │⚔️  │ │🛡️  │ │🔥  │ │💨  │ │🌿  │ │⚡  │ │🎯  │ │🗡️  │     │
              │  │    │ │    │ │2.5s│ │    │ │    │ │1.2s│ │    │ │    │     │
              │  └──1─┘ └──2─┘ └──3─┘ └──4─┘ └──5─┘ └──6─┘ └──7─┘ └──8─┘     │
              │                                                                │
              │  ┌────┐ ┌────┐ ┌────┐ ┌────┐   ┌────────┐  ┌────────┐         │
              │  │🧪  │ │🍖  │ │📜  │ │🐎  │   │ HEALTH │  │  MANA  │         │
              │  │x12 │ │x5  │ │    │ │    │   │████░░░░│  │██████░░│         │
              │  └──9─┘ └──0─┘ └──-─┘ └──=─┘   └────────┘  └────────┘         │
              │                                                                │
              └────────────────────────────────────────────────────────────────┘

Slot States:
┌────┐  Normal - Ready to use
│    │
└────┘

┌────┐  Cooldown - Shows remaining time
│2.5s│
│░░░░│  Cooldown sweep overlay
└────┘

┌────┐  Consumable - Shows quantity
│x12 │
└────┘

┌────┐  Empty - Drag ability here
│ + │
└────┘
```

## Structure

```
div.hud-action-bar[data-hyui-layer="hud"]
├── div.bar-title → "ACTION BAR"
│
├── div.primary-slots
│   └── {{#each slots1to8}}
│       div.action-slot[data-slot="{{$index}}"][data-bound="{{$keybind}}"]
│           ├── span.item-icon[data-hyui-item-id="{{$abilityIcon}}"]
│           │   OR img.ability-icon[src="{{$icon}}"]
│           ├── div.cooldown-overlay (if on cooldown)
│           │   └── p.cooldown-text → "{{$cooldown}}"
│           ├── p.slot-keybind → "{{$keybind}}"
│           └── p.stack-count (if consumable) → "x{{$count}}"
│   {{/each}}
│
├── div.secondary-slots
│   └── {{#each slots9to12}}
│       div.action-slot → (same structure)
│   {{/each}}
│
└── div.resource-bars
    ├── div.health-bar
    │   ├── p.bar-label → "HEALTH"
    │   └── progress.health-progress[value="{{$healthPercent}}"]
    └── div.mana-bar
        ├── p.bar-label → "MANA"
        └── progress.mana-progress[value="{{$manaPercent}}"]
```

## Components Used

| Component | Count | Purpose |
|-----------|-------|---------|
| `widget-action-slot` | 12 | Ability slots |
| `c-progress` | 2 | Health/mana bars |

## Data Bindings

| Variable | Type | Source |
|----------|------|--------|
| `$slots` | List | ActionBarService |
| `$slots[].ability` | Object | Bound ability |
| `$slots[].cooldown` | Number | Remaining CD |
| `$slots[].charges` | Number | For consumables |
| `$healthPercent` | Number | 0-100 |
| `$manaPercent` | Number | 0-100 |

## Slot Widget Detail

```
widget-action-slot
├── img.ability-icon        → 40×40 icon
├── div.cooldown-sweep     → Radial sweep animation
├── p.cooldown-remaining   → "2.5s" text
├── p.keybind-label        → "1" (bottom corner)
├── p.charges              → "x12" (for consumables)
└── div.unusable-overlay   → Gray when out of mana/range
```

## Interactions

| Element | Event | Action |
|---------|-------|--------|
| Slot | Click | Use ability |
| Slot | Right-click | Open ability tooltip |
| Slot | Drag from | Move ability |
| Slot | Drop onto | Place ability |
| Keybind (1-0,-,=) | Press | Use corresponding slot |
| Shift+Keybind | Press | Secondary bar (if enabled) |

## States

### Ready
- Normal appearance
- Responds to click/keybind

### On Cooldown
- Dark overlay with sweep
- Time remaining shown
- Cannot activate

### Out of Resource
- Blue/gray overlay
- "Not enough mana" hint

### Out of Range
- Red overlay
- "Out of range" hint

### Empty Slot
- Plus icon or empty
- Drop target highlight on drag

### Consumable
- Shows remaining count
- Grays out at 0

## Styling Notes

- Slots: 48px × 48px
- Slot border: Dark with subtle glow
- Keybind label: Small, bottom-right
- Cooldown text: Bold, centered
- Cooldown sweep: Clockwise radial
- Health bar: Red gradient
- Mana bar: Blue gradient
- Resource bars: 120px wide each
- Background: Dark, semi-transparent
- Hover: Subtle glow/scale
