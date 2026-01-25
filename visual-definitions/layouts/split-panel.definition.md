# Layout: Split Panel

> Two equal-width panels side by side. Used for comparing or exchanging between two sources.

## Context
- **Type**: Layout Template
- **Usage**: Trade window, Marketplace (browse/cart), Equipment comparison

## Dimensions
- **Overlay**: Full screen
- **Container**: 700px width, 500px height, centered
- **Left Panel**: 50% width (flex-weight: 1)
- **Right Panel**: 50% width (flex-weight: 1)

## ASCII Wireframe

```
┌──────────────────────────────────────────────────────────────────────────────┐
│░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│
│░░░░┌────────────────────────────────────────────────────────────────────┐░░░░│
│░░░░│                         PAGE TITLE                                 │░░░░│
│░░░░├───────────────────────────────┬────────────────────────────────────┤░░░░│
│░░░░│                               │                                    │░░░░│
│░░░░│     {{$leftPanelTitle}}       │      {{$rightPanelTitle}}          │░░░░│
│░░░░│     ─────────────────────     │      ──────────────────────        │░░░░│
│░░░░│                               │                                    │░░░░│
│░░░░│     {{$leftContent}}          │      {{$rightContent}}             │░░░░│
│░░░░│                               │                                    │░░░░│
│░░░░│          (50%)                │            (50%)                   │░░░░│
│░░░░│                               │                                    │░░░░│
│░░░░├───────────────────────────────┴────────────────────────────────────┤░░░░│
│░░░░│                         {{$footerContent}}                         │░░░░│
│░░░░└────────────────────────────────────────────────────────────────────┘░░░░│
│░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│
└──────────────────────────────────────────────────────────────────────────────┘
```

## Structure

```
page-overlay
└── container.layout-split-panel
    ├── container-title
    └── container-contents
        ├── div.layout-panels (layout-mode: Left)
        │   ├── div.layout-panel-left (flex-weight: 1)
        │   │   ├── p.panel-title → {{$leftPanelTitle}}
        │   │   └── div.panel-content → {{$leftContent}}
        │   ├── div.layout-divider
        │   └── div.layout-panel-right (flex-weight: 1)
        │       ├── p.panel-title → {{$rightPanelTitle}}
        │       └── div.panel-content → {{$rightContent}}
        └── div.layout-footer (optional)
            └── {{$footerContent}}
```

## Slots

| Slot | Required | Description |
|------|----------|-------------|
| `$pageTitle` | Yes | Container header title |
| `$leftPanelTitle` | No | Left panel header |
| `$rightPanelTitle` | No | Right panel header |
| `$leftContent` | Yes | Left panel content |
| `$rightContent` | Yes | Right panel content |
| `$footerContent` | No | Footer area (confirm/cancel buttons) |

## CSS Classes

| Class | Purpose |
|-------|---------|
| `.layout-split-panel` | Container modifier for split layout |
| `.layout-panels` | Horizontal flex container |
| `.layout-panel-left` | Left panel |
| `.layout-panel-right` | Right panel |
| `.layout-divider` | Vertical separator |
| `.layout-footer` | Bottom action area |
| `.panel-title` | Panel header label |
| `.panel-content` | Panel body |

## Styling Notes

- Equal flex-weight (1:1) for balanced split
- Divider: 2px solid `--border-default`
- Footer separated by top border
- Each panel has internal padding: `--spacing-md`
- Panel titles use `--text-secondary` color, smaller font

## Common Patterns

### Trade Window
```
leftPanelTitle:   "Your Offer"
leftContent:      Your item slots (9-27 slots)
rightPanelTitle:  "Their Offer"  
rightContent:     Their item slots
footerContent:    [Accept] [Decline] buttons + lock status
```

### Marketplace Browse
```
leftPanelTitle:   "Browse Listings"
leftContent:      Search + item grid
rightPanelTitle:  "Your Cart"
rightContent:     Selected items + total price
footerContent:    [Clear Cart] [Purchase] buttons
```

### Item Comparison
```
leftPanelTitle:   "Equipped"
leftContent:      Current item stats
rightPanelTitle:  "New Item"
rightContent:     Comparison item stats (diff highlighted)
footerContent:    [Equip] [Discard] buttons
```
