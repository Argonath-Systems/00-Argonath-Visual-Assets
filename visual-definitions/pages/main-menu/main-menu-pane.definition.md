# Page: Main Menu Pane

> ESC menu with unified navigation to all game systems.

## Context
- **Domain**: Core
- **Spec Reference**: N/A (Core navigation)
- **Type**: Page
- **Layout**: `layout-fullscreen` (centered, smaller container)

## Trigger
- ESC key press during gameplay
- System menu button in HUD (if visible)

## Dimensions
- **Container**: 400px width, 500px height

## ASCII Wireframe

```
┌────────────────────────────────────────────────────────────────┐
│░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│
│░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│
│░░░░░░░░░░░┌──────────────────────────────────────┐░░░░░░░░░░░░░│
│░░░░░░░░░░░│          LORD OF THE TALES           │░░░░░░░░░░░░░│
│░░░░░░░░░░░│              ══════════              │░░░░░░░░░░░░░│
│░░░░░░░░░░░│                                      │░░░░░░░░░░░░░│
│░░░░░░░░░░░│   ┌────────────────────────────┐     │░░░░░░░░░░░░░│
│░░░░░░░░░░░│   │      Resume Game           │     │░░░░░░░░░░░░░│
│░░░░░░░░░░░│   └────────────────────────────┘     │░░░░░░░░░░░░░│
│░░░░░░░░░░░│   ┌────────────────────────────┐     │░░░░░░░░░░░░░│
│░░░░░░░░░░░│   │      Character             │     │░░░░░░░░░░░░░│
│░░░░░░░░░░░│   └────────────────────────────┘     │░░░░░░░░░░░░░│
│░░░░░░░░░░░│   ┌────────────────────────────┐     │░░░░░░░░░░░░░│
│░░░░░░░░░░░│   │      Social                │     │░░░░░░░░░░░░░│
│░░░░░░░░░░░│   └────────────────────────────┘     │░░░░░░░░░░░░░│
│░░░░░░░░░░░│   ┌────────────────────────────┐     │░░░░░░░░░░░░░│
│░░░░░░░░░░░│   │      Settings              │     │░░░░░░░░░░░░░│
│░░░░░░░░░░░│   └────────────────────────────┘     │░░░░░░░░░░░░░│
│░░░░░░░░░░░│   ┌────────────────────────────┐     │░░░░░░░░░░░░░│
│░░░░░░░░░░░│   │      Quit to Menu          │     │░░░░░░░░░░░░░│
│░░░░░░░░░░░│   └────────────────────────────┘     │░░░░░░░░░░░░░│
│░░░░░░░░░░░│                                      │░░░░░░░░░░░░░│
│░░░░░░░░░░░│         v1.0.0 | Server: Anduril     │░░░░░░░░░░░░░│
│░░░░░░░░░░░└──────────────────────────────────────┘░░░░░░░░░░░░░│
│░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│
└────────────────────────────────────────────────────────────────┘
```

## Structure

```
page-overlay
└── container.main-menu-pane
    └── container-contents
        ├── div.menu-header
        │   ├── p.menu-title → "LORD OF THE TALES"
        │   └── div.menu-divider
        │
        ├── div.menu-buttons
        │   ├── button#btn-resume.c-button.primary → "Resume Game"
        │   ├── button#btn-character.c-button → "Character"
        │   ├── button#btn-social.c-button → "Social"
        │   ├── button#btn-settings.c-button → "Settings"
        │   └── button#btn-quit.c-button.danger → "Quit to Menu"
        │
        └── div.menu-footer
            └── p.version-info → "v{{$version}} | Server: {{$serverName}}"
```

## Components Used

| Component | Count | Purpose |
|-----------|-------|---------|
| `c-button` | 5 | Menu navigation buttons |
| `c-label` | 2 | Title, version info |
| `c-divider` | 1 | Visual separator |

## Data Bindings

| Variable | Type | Source | Example |
|----------|------|--------|---------|
| `$version` | String | Config | "1.0.0" |
| `$serverName` | String | Server | "Anduril" |

## Interactions

| Element | Event | Action |
|---------|-------|--------|
| `#btn-resume` | Click | Close menu, resume gameplay |
| `#btn-character` | Click | Open Character page |
| `#btn-social` | Click | Open Social panel |
| `#btn-settings` | Click | Open Settings page |
| `#btn-quit` | Click | Open confirm modal → disconnect |

## States

### Default
- All buttons enabled
- Resume highlighted as primary action

### Modal Active
- Background buttons disabled
- Confirmation modal visible

## Styling Notes

- Title uses larger font (`--font-size-2xl`) with `--lotr-gold` color
- Divider is decorative with ornamental styling
- Buttons stacked vertically with `gap: 12`
- Button width: 80% of container, centered
- Footer text: `--text-muted`, `--font-size-sm`
