# HUD: Secondary Toolbar

> Additional ability/item bar for combat rotation.

## Context
- **Domain**: 07-Combat
- **Spec Reference**: `07-Combat/SM-10-secondary-toolbar.md`
- **Type**: HUD Widget
- **Position**: Above primary action bar

## Trigger
- Enabled in settings
- Toggle: `Shift+T`

## Dimensions
- **Container**: ~500px width (10 slots × 48px + spacing)
- **Position**: Centered, above action bar

## ASCII Wireframe

```
                                                                              
             ┌────────────────────────────────────────────────────────────┐
             │  ┌────┐ ┌────┐ ┌────┐ ┌────┐ ┌────┐ ┌────┐ ┌────┐ ┌────┐ │
             │  │🌙  │ │🔮  │ │⚡  │ │🌊  │ │🎭  │ │📿  │ │🗺  │ │🔔  │ │
             │  │    │ │    │ │5.0s│ │    │ │    │ │    │ │    │ │    │ │
             │  └Sh+1┘ └Sh+2┘ └Sh+3┘ └Sh+4┘ └Sh+5┘ └Sh+6┘ └Sh+7┘ └Sh+8┘ │
             │                                                            │
             │  Page: [1] [2] [3]                    [Lock] [Config]      │
             └────────────────────────────────────────────────────────────┘

             ┌────────────────────────────────────────────────────────────┐
             │  ┌────┐ ┌────┐ ┌────┐ ┌────┐ ┌────┐ ┌────┐ ┌────┐ ┌────┐ │
             │  │⚔️  │ │🛡️  │ │🔥  │ │💨  │ │🌿  │ │⚡  │ │🎯  │ │🗡️  │ │
             │  │    │ │    │ │2.5s│ │    │ │    │ │1.2s│ │    │ │    │ │
             │  └──1─┘ └──2─┘ └──3─┘ └──4─┘ └──5─┘ └──6─┘ └──7─┘ └──8─┘ │
             │                                         (Primary Action Bar)
```

## Structure

```
div.hud-secondary-toolbar[data-hyui-layer="hud"]
├── div.toolbar-slots
│   └── {{#each slots}}
│       div.action-slot[data-slot="{{$index}}"][data-bound="Shift+{{$key}}"]
│           ├── img.ability-icon[src="{{$icon}}"]
│           │   OR span.item-icon[data-hyui-item-id="{{$itemId}}"]
│           ├── div.cooldown-overlay
│           │   └── p.cooldown-text → "{{$cooldown}}"
│           ├── p.slot-keybind → "Sh+{{$key}}"
│           └── p.stack-count (if item) → "x{{$count}}"
│   {{/each}}
│
└── div.toolbar-controls
    ├── div.page-selector
    │   ├── button.page-btn[data-page="1"] → "[1]"
    │   ├── button.page-btn[data-page="2"] → "[2]"
    │   └── button.page-btn[data-page="3"] → "[3]"
    ├── button#btn-lock → "Lock"
    └── button#btn-config → "Config"
```

## Components Used

| Component | Count | Purpose |
|-----------|-------|---------|
| `widget-action-slot` | 8 | Ability/item slots |
| `c-button` | 5 | Page buttons, controls |

## Data Bindings

| Variable | Type | Source |
|----------|------|--------|
| `$slots` | List | SecondaryToolbarService |
| `$currentPage` | Number | 1-3 |
| `$isLocked` | Boolean | Edit lock state |
| `$slots[].cooldown` | Number | Remaining CD |

## Interactions

| Element | Event | Action |
|---------|-------|--------|
| Slot | Click | Use ability/item |
| Slot | Shift+Click | (When locked) Use |
| Slot | Drag | Move/swap abilities |
| Slot | Right-click | Remove/options |
| Shift+1-8 | Press | Use corresponding slot |
| Page buttons | Click | Switch toolbar page |
| Lock | Click | Toggle edit lock |
| Config | Click | Open toolbar settings |

## States

### Unlocked
- Slots can be rearranged
- Drag-drop enabled

### Locked
- No rearranging
- Only use actions

### Page Selected
- Current page highlighted
- Slots show that page's content

### On Cooldown
- Dark overlay with sweep
- Time remaining

### Empty Slot
- Plus icon
- Drag target

## Styling Notes

- Matches primary action bar style
- Slots: 48px × 48px
- Keybind: "Sh+X" format
- Page buttons: Small, numbered
- Lock icon: Padlock when locked
- Slightly narrower than primary bar
- Positioned to not overlap primary
- Can be positioned: above, left, right
