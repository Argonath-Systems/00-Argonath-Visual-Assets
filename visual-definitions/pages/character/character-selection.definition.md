# Page: Character Selection

> Multi-character selection screen for account-based character management.

## Context
- **Domain**: 09-Character
- **Spec Reference**: `09-Character/03c-multi-character.md`
- **Type**: Page
- **Layout**: `layout-fullscreen`

## Trigger
- Login flow after account authentication
- "Change Character" from main menu

## Dimensions
- **Container**: 800px width, 550px height

## ASCII Wireframe

```
┌────────────────────────────────────────────────────────────────────────────────┐
│░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│
│░░┌──────────────────────────────────────────────────────────────────────────┐░░│
│░░│                          SELECT CHARACTER                                │░░│
│░░├──────────────────────────────────────────────────────────────────────────┤░░│
│░░│                                                                          │░░│
│░░│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐     │░░│
│░░│  │             │  │             │  │             │  │      +      │     │░░│
│░░│  │   [Avatar]  │  │   [Avatar]  │  │   [Avatar]  │  │             │     │░░│
│░░│  │             │  │             │  │             │  │   CREATE    │     │░░│
│░░│  │─────────────│  │─────────────│  │─────────────│  │     NEW     │     │░░│
│░░│  │ Arathorn    │  │ Legolas     │  │ Gimli       │  │             │     │░░│
│░░│  │ Lvl 42 Human│  │ Lvl 38 Elf  │  │ Lvl 25 Dwarf│  │             │     │░░│
│░░│  │ Gondor      │  │ Rivendell   │  │ Erebor      │  │             │     │░░│
│░░│  └─────────────┘  └─────────────┘  └─────────────┘  └─────────────┘     │░░│
│░░│       [●]              [ ]              [ ]                              │░░│
│░░│                                                                          │░░│
│░░├──────────────────────────────────────────────────────────────────────────┤░░│
│░░│                                                                          │░░│
│░░│  Selected: Arathorn                    Last played: 2 hours ago          │░░│
│░░│                                                                          │░░│
│░░│       [Delete Character]                        [Enter World]            │░░│
│░░│                                                                          │░░│
│░░└──────────────────────────────────────────────────────────────────────────┘░░│
│░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│
└────────────────────────────────────────────────────────────────────────────────┘
```

## Structure

```
page-overlay
└── container.character-selection-page
    ├── container-title → "SELECT CHARACTER"
    └── container-contents
        ├── div.character-grid (layout-mode: Left, gap: 16)
        │   │
        │   ├── {{#each characters}}
        │   │   └── div.character-card[data-id="{{$id}}"]
        │   │       ├── div.card-avatar
        │   │       │   └── img.avatar-image[src="{{$avatarUrl}}"]
        │   │       ├── div.card-info
        │   │       │   ├── p.char-name → "{{$name}}"
        │   │       │   ├── p.char-level → "Lvl {{$level}} {{$race}}"
        │   │       │   └── p.char-origin → "{{$origin}}"
        │   │       └── div.card-selector
        │   │           └── input[type="checkbox"].char-select
        │   │   {{/each}}
        │   │
        │   └── div.character-card.create-new
        │       ├── p.create-icon → "+"
        │       └── p.create-label → "CREATE NEW"
        │
        └── div.selection-footer
            ├── div.footer-info
            │   ├── p.selected-name → "Selected: {{$selectedName}}"
            │   └── p.last-played → "Last played: {{$lastPlayed}}"
            └── div.footer-actions
                ├── button#btn-delete.c-button.danger → "Delete Character"
                └── button#btn-enter.c-button.primary → "Enter World"
```

## Components Used

| Component | Count | Purpose |
|-----------|-------|---------|
| `widget-character-card` | N+1 | Character display + create new |
| `c-button` | 2 | Delete, Enter World actions |
| `c-checkbox` | N | Character selection indicator |
| `c-label` | Multiple | Names, levels, info text |

## Data Bindings

| Variable | Type | Source | Example |
|----------|------|--------|---------|
| `$characters` | List | AccountAPI | Character array |
| `$characters[].id` | String | - | "char_001" |
| `$characters[].name` | String | - | "Arathorn" |
| `$characters[].level` | Number | - | 42 |
| `$characters[].race` | String | - | "Human" |
| `$characters[].origin` | String | - | "Gondor" |
| `$characters[].avatarUrl` | String | - | Avatar image URL |
| `$selectedName` | String | Selection | Currently selected name |
| `$lastPlayed` | String | Computed | "2 hours ago" |

## Interactions

| Element | Event | Action |
|---------|-------|--------|
| `.character-card` | Click | Select character |
| `.create-new` | Click | Navigate to Character Creation |
| `#btn-delete` | Click | Open delete confirmation modal |
| `#btn-enter` | Click | Load world with selected character |

## States

### Default
- First character pre-selected
- Enter World button enabled

### No Characters
- Only "Create New" card visible
- Footer hidden or shows "Create your first character"

### Selected
- Selected card has accent border
- Footer shows selected character info

### Confirm Delete
- Modal overlay with confirmation
- Type character name to confirm

## Styling Notes

- Character cards: 150px × 200px
- Avatar area: Square, top portion of card
- Card has `--bg-panel` background with `--border-default`
- Selected card: `--border-accent` (gold) border
- Hover: `--bg-hover` background
- Create New card: Dashed border, muted styling
- Grid uses horizontal layout with wrap
