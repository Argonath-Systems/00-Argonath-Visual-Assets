# Layout: Modal Page

> Small centered dialog for confirmations, quick actions, and focused interactions.

## Context
- **Type**: Layout Template
- **Usage**: Confirmations, item details, keybind editing, loot rolls

## Dimensions
- **Overlay**: Full screen with darker overlay
- **Container**: 350px width, auto height (content-based), centered
- **Max Height**: 400px

## ASCII Wireframe

```
┌──────────────────────────────────────────────────────────────────────────────┐
│▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓│
│▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓│
│▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓│
│▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓┌─────────────────────────────────┐▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓│
│▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓│         MODAL TITLE             │▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓│
│▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓├─────────────────────────────────┤▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓│
│▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓│                                 │▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓│
│▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓│       {{$modalContent}}         │▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓│
│▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓│                                 │▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓│
│▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓├─────────────────────────────────┤▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓│
│▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓│    [Cancel]        [Confirm]    │▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓│
│▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓└─────────────────────────────────┘▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓│
│▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓│
│▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓│
│▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓│
└──────────────────────────────────────────────────────────────────────────────┘
▓ = Heavy overlay (bg-screen-overlay at 85% opacity)
```

## Structure

```
modal#{{$modalId}}
├── div.modal-backdrop
└── div.modal-content.layout-modal-page
    ├── div.modal-header
    │   ├── p.modal-title → {{$modalTitle}}
    │   └── button.modal-close[data-close-modal] (optional)
    ├── div.modal-body
    │   └── {{$modalContent}}
    └── div.modal-footer (optional)
        └── {{$footerContent}}
```

## Slots

| Slot | Required | Description |
|------|----------|-------------|
| `$modalId` | Yes | Unique modal identifier |
| `$modalTitle` | Yes | Modal header title |
| `$modalContent` | Yes | Modal body content |
| `$footerContent` | No | Footer with action buttons |
| `$showClose` | No | Show X close button (default: true) |

## CSS Classes

| Class | Purpose |
|-------|---------|
| `.modal` | Modal root (hidden by default) |
| `.modal-backdrop` | Fullscreen click-to-close overlay |
| `.modal-content` | Dialog container |
| `.layout-modal-page` | Modal sizing and centering |
| `.modal-header` | Title bar |
| `.modal-title` | Title text |
| `.modal-close` | Close button |
| `.modal-body` | Content area |
| `.modal-footer` | Action buttons area |

## Styling Notes

- Backdrop: `#000000(0.85)` - darker than page overlays
- Modal background: `--bg-panel` with `--border-accent` border
- Header has bottom border separator
- Footer has top border separator
- Footer buttons use `layout-mode: Right` with `gap: 8`
- Close button positioned in title bar corner

## Interaction Patterns

### Opening
```html
<button data-open-modal="confirm-delete">Delete Item</button>
```

### Closing
```html
<!-- Via backdrop click (default behavior) -->
<!-- Via close button -->
<button class="modal-close" data-close-modal>×</button>
<!-- Via action button -->
<button id="cancel-btn" data-close-modal>Cancel</button>
```

### Programmatic Control
```java
ctx.openModal("confirm-delete");
ctx.closeModal("confirm-delete");
ctx.isModalOpen("confirm-delete");
```

## Common Patterns

### Confirmation Modal
```
modalTitle:    "Confirm Delete"
modalContent:  "Are you sure you want to delete this item?"
footerContent: [Cancel] [Delete] buttons
```

### Item Details Modal
```
modalTitle:    "{{$itemName}}"
modalContent:  Item icon + stats + description
footerContent: [Close] or [Equip] [Sell] buttons
```

### Input Modal
```
modalTitle:    "Rename Character"
modalContent:  Text input field + validation message
footerContent: [Cancel] [Save] buttons
```
