# Page: Character Creation

> Full character creation flow: Race selection, appearance customization, attribute allocation, name entry.

## Context
- **Domain**: 09-Character
- **Spec Reference**: `09-Character/03a-races-origins.md`, `26-character-customization-system.md`
- **Type**: Page
- **Layout**: `layout-fullscreen` with internal step navigation

## Trigger
- "Create New" from Character Selection
- Fresh account first login

## Dimensions
- **Container**: 900px width, 650px height

## ASCII Wireframe (Step 1: Race Selection)

```
┌────────────────────────────────────────────────────────────────────────────────┐
│░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│
│░░┌──────────────────────────────────────────────────────────────────────────┐░░│
│░░│                        CREATE YOUR CHARACTER                             │░░│
│░░├──────────────────────────────────────────────────────────────────────────┤░░│
│░░│  Step: [1.Race]────[2.Appearance]────[3.Name]                            │░░│
│░░├──────────────────────────────────────────────────────────────────────────┤░░│
│░░│                                                                          │░░│
│░░│  ┌─────────────────────────────────┬────────────────────────────────┐    │░░│
│░░│  │         CHOOSE RACE             │        RACE PREVIEW            │    │░░│
│░░│  │                                 │                                │    │░░│
│░░│  │  ┌───────┐  ┌───────┐          │     ┌──────────────────┐       │    │░░│
│░░│  │  │  ELF  │  │ DWARF │          │     │                  │       │    │░░│
│░░│  │  │ [img] │  │ [img] │          │     │                  │       │    │░░│
│░░│  │  │  ●    │  │       │          │     │   [3D Preview]   │       │    │░░│
│░░│  │  └───────┘  └───────┘          │     │                  │       │    │░░│
│░░│  │  ┌───────┐  ┌───────┐          │     │                  │       │    │░░│
│░░│  │  │ HUMAN │  │  ORC  │          │     └──────────────────┘       │    │░░│
│░░│  │  │ [img] │  │ [img] │          │                                │    │░░│
│░░│  │  │       │  │       │          │     Elf                        │    │░░│
│░░│  │  └───────┘  └───────┘          │     ───────────────────        │    │░░│
│░░│  │  ┌───────┐                     │     Graceful and immortal,     │    │░░│
│░░│  │  │HOBBIT │                     │     Elves are masters of       │    │░░│
│░░│  │  │ [img] │                     │     archery and magic.         │    │░░│
│░░│  │  └───────┘                     │                                │    │░░│
│░░│  │                                 │     Bonuses:                   │    │░░│
│░░│  │                                 │     • +20 Agility              │    │░░│
│░░│  │                                 │     • Night Vision             │    │░░│
│░░│  │                                 │     • Forest Speed             │    │░░│
│░░│  └─────────────────────────────────┴────────────────────────────────┘    │░░│
│░░│                                                                          │░░│
│░░│                          [Back]              [Next: Appearance →]        │░░│
│░░└──────────────────────────────────────────────────────────────────────────┘░░│
└────────────────────────────────────────────────────────────────────────────────┘
```

## Step Flow

| Step | Name | Description |
|------|------|-------------|
| 1 | Race | Select base race (Elf, Dwarf, Human, Hobbit, Orc) |
| 2 | Appearance | Customize visual features |
| 3 | Name | Enter character name, generate options |

## Structure (Step 1: Race)

```
page-overlay
└── container.character-creation-page
    ├── container-title → "CREATE YOUR CHARACTER"
    └── container-contents
        ├── div.step-indicator
        │   ├── div.step.active[data-step="1"] → "1. Race"
        │   ├── div.step-connector
        │   ├── div.step[data-step="2"] → "2. Appearance"
        │   ├── div.step-connector
        │   └── div.step[data-step="3"] → "3. Name"
        │
        ├── div.step-content.layout-split-panel
        │   ├── div.selection-panel
        │   │   ├── p.panel-title → "CHOOSE RACE"
        │   │   └── div.race-grid
        │   │       ├── {{#each races}}
        │   │       │   └── div.race-option[data-race="{{$id}}"]
        │   │       │       ├── img.race-icon[src="{{$icon}}"]
        │   │       │       └── p.race-name → "{{$name}}"
        │   │       {{/each}}
        │   │
        │   └── div.preview-panel
        │       ├── div.preview-model
        │       │   └── img.avatar-preview[src="{{$previewUrl}}"]
        │       └── div.preview-info
        │           ├── p.preview-title → "{{$selectedRace.name}}"
        │           ├── p.preview-description → "{{$selectedRace.description}}"
        │           └── div.bonus-list
        │               └── {{#each selectedRace.bonuses}}
        │                   └── p.bonus-item → "• {{$text}}"
        │               {{/each}}
        │
        └── div.step-navigation
            ├── button#btn-back.c-button → "Back"
            └── button#btn-next.c-button.primary → "Next: Appearance →"
```

## ASCII Wireframe (Step 2: Appearance)
│  ┌─────────────────────────────────┬───────────────────────────────────┐    │
│  │        APPEARANCE OPTIONS       │         CHARACTER PREVIEW         │    │
│  │                                 │                                   │    │
│  │  Skin Tone                      │      ┌───────────────────┐        │    │
│  │  [○] [○] [○] [●] [○] [○]       │      │                   │        │    │
│  │                                 │      │                   │        │    │
│  │  Hair Style                     │      │   [3D Rotating    │        │    │
│  │  [< ]  Long Braided   [ >]     │      │     Preview]      │        │    │
│  │                                 │      │                   │        │    │
│  │  Hair Color                     │      │                   │        │    │
│  │  [○] [○] [●] [○] [○]           │      └───────────────────┘        │    │
│  │                                 │                                   │    │
│  │  Eye Color                      │      [◄ Rotate] [Reset] [Rotate ►]│    │
│  │  [○] [●] [○] [○]               │                                   │    │
│  │                                 │                                   │    │
│  │  Height     [────●────]         │                                   │    │
│  │  Build      [──────●──]         │                                   │    │
│  │                                 │                                   │    │
│  └─────────────────────────────────┴───────────────────────────────────┘    │
│                                                                             │
│                    [← Back: Race]                [Next: Name →]             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Components Used

| Component | Count | Purpose |
|-----------|-------|---------|
| `widget-race-selector` | 1 | Race selection grid |
| `widget-avatar-preview` | 1 | 3D character preview |
| `widget-color-picker` | 4 | Skin, hair, eye colors |
| `widget-style-selector` | 2 | Hair style, face shape |
| `c-slider` | 2 | Height, build |
| `c-input` | 1 | Name entry |
| `c-button` | 3+ | Navigation, randomize |

## Data Bindings

| Variable | Type | Source |
|----------|------|--------|
| `$races` | List | RaceConfig |
| `$selectedRace` | Object | User selection |
| `$appearance` | Object | Customization state |
| `$characterName` | String | User input |
| `$nameValid` | Boolean | Validation result |

## Interactions

| Element | Event | Action |
|---------|-------|--------|
| `.race-option` | Click | Select race, update preview |
| Color pickers | Change | Update preview appearance |
| Sliders | Change | Update preview scale |
| `#btn-randomize` | Click | Random appearance values |
| `#btn-back` | Click | Previous step |
| `#btn-next` | Click | Next step or create |

## States

### Step Validation
- Each step must be valid before proceeding
- Invalid: Next button disabled

### Name Validation
- Check for profanity filter
- Check for uniqueness
- Show inline validation message

### Creating
- All inputs disabled
- "Creating..." button state
- Progress indicator

## Styling Notes

- Step indicator: Horizontal dots with connectors
- Active step: `--lotr-gold` color
- Completed steps: Checkmark icon
- Preview panel: Dark background for contrast
- Color swatches: Circular, 24px, clickable
- Sliders: Full width in option panel
