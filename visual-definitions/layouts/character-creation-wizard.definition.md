# Layout: Character Creation Wizard

> Multi-step wizard layout for new character creation with step indicator.

## Context
- **Type**: Layout Template
- **Purpose**: Guide player through character creation steps
- **Trigger**: "Create New Character" from character selection

## Dimensions
- **Container**: 1000px width, 700px height
- **Step Indicator**: 100% width, 60px height
- **Content Area**: 100% width, remaining height
- **Navigation**: 100% width, 60px height (footer)

## ASCII Wireframe

```
┌────────────────────────────────────────────────────────────────────────────────────────────┐
│░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│
│░░┌──────────────────────────────────────────────────────────────────────────────────────┐░░│
│░░│                           CREATE YOUR CHARACTER                                      │░░│
│░░├──────────────────────────────────────────────────────────────────────────────────────┤░░│
│░░│                                                                                      │░░│
│░░│   STEP INDICATOR                                                                     │░░│
│░░│   ═══════════════════════════════════════════════════════════════════════════════    │░░│
│░░│                                                                                      │░░│
│░░│      ●━━━━━━━━━━━━●━━━━━━━━━━━━○━━━━━━━━━━━━○━━━━━━━━━━━━○                           │░░│
│░░│      1            2            3            4            5                           │░░│
│░░│    RACE        ORIGIN     APPEARANCE      NAME       CONFIRM                         │░░│
│░░│   (complete)  (current)                                                              │░░│
│░░│                                                                                      │░░│
│░░├──────────────────────────────────────────────────────────────────────────────────────┤░░│
│░░│                                                                                      │░░│
│░░│                                                                                      │░░│
│░░│                                                                                      │░░│
│░░│                         ┌────────────────────────────────┐                           │░░│
│░░│                         │                                │                           │░░│
│░░│                         │      STEP CONTENT AREA         │                           │░░│
│░░│                         │                                │                           │░░│
│░░│                         │   (Loads appropriate step      │                           │░░│
│░░│                         │    component based on          │                           │░░│
│░░│                         │    current step)               │                           │░░│
│░░│                         │                                │                           │░░│
│░░│                         └────────────────────────────────┘                           │░░│
│░░│                                                                                      │░░│
│░░│                                                                                      │░░│
│░░│                                                                                      │░░│
│░░├──────────────────────────────────────────────────────────────────────────────────────┤░░│
│░░│                                                                                      │░░│
│░░│   [Cancel]                                            [◀ Back]    [Next ▶]           │░░│
│░░│                                                                                      │░░│
│░░└──────────────────────────────────────────────────────────────────────────────────────┘░░│
└────────────────────────────────────────────────────────────────────────────────────────────┘

Step Indicator Legend:
● = Completed step (clickable to go back)
◉ = Current step (highlighted)
○ = Future step (not clickable)
━ = Progress line (filled for completed)
─ = Progress line (empty for future)
```

## Creation Steps

| Step | Name | Content | Validation |
|------|------|---------|------------|
| 1 | Race | Race selection grid | Must select race |
| 2 | Origin | Origin/background selection | Must select origin |
| 3 | Appearance | Face, hair, body customization | Optional defaults |
| 4 | Name | Character name input | Valid unique name |
| 5 | Confirm | Summary review | All steps complete |

## Structure

```
page-overlay
└── container.character-creation-wizard
    ├── container-title → "CREATE YOUR CHARACTER"
    │
    ├── div.step-indicator
    │   └── {{#each steps}}
    │       div.step-item[data-step="{{$index}}"][data-state="{{$state}}"]
    │           ├── div.step-connector (if not first)
    │           │   └── div.connector-fill[data-complete="{{$prevComplete}}"]
    │           ├── div.step-circle
    │           │   └── span.step-number → "{{$index}}"
    │           └── div.step-label
    │               ├── p.step-name → "{{$name}}"
    │               └── p.step-status → "({{$status}})"
    │   {{/each}}
    │
    ├── div.step-content-area
    │   ├── div.step-content#step-race[data-step="1"]
    │   │   └── {{@component:creation-step-race}}
    │   ├── div.step-content#step-origin[data-step="2"]
    │   │   └── {{@component:creation-step-origin}}
    │   ├── div.step-content#step-appearance[data-step="3"]
    │   │   └── {{@component:creation-step-appearance}}
    │   ├── div.step-content#step-name[data-step="4"]
    │   │   └── {{@component:creation-step-name}}
    │   └── div.step-content#step-confirm[data-step="5"]
    │       └── {{@component:creation-step-confirm}}
    │
    └── div.wizard-navigation
        ├── button#btn-cancel.c-button.danger → "Cancel"
        ├── div.nav-spacer
        ├── button#btn-back.c-button.secondary → "◀ Back"
        └── button#btn-next.c-button.primary → "Next ▶"
            (or "Create Character" on final step)
```

## Step Content Components

### Step 1: Race Selection
```
┌────────────────────────────────────────────────────────────────────┐
│  Choose your race:                                                 │
│                                                                    │
│  ┌─────────┐  ┌─────────┐  ┌─────────┐  ┌─────────┐  ┌─────────┐  │
│  │ [Human] │  │  [Elf]  │  │ [Dwarf] │  │ [Hobbit]│  │[Dunadan]│  │
│  │         │  │         │  │         │  │         │  │         │  │
│  │  Human  │  │   Elf   │  │  Dwarf  │  │  Hobbit │  │ Dúnedain│  │
│  └─────────┘  └─────────┘  └─────────┘  └─────────┘  └─────────┘  │
│                                                                    │
│  ┌──────────────────────────────────────────────────────────────┐ │
│  │  RACE INFO                                                    │ │
│  │  Elves are immortal beings...                                │ │
│  │  Bonuses: +10 Agility, +5 Spirit                             │ │
│  └──────────────────────────────────────────────────────────────┘ │
└────────────────────────────────────────────────────────────────────┘
```

### Step 2: Origin Selection
```
┌────────────────────────────────────────────────────────────────────┐
│  Choose your origin:                                               │
│                                                                    │
│  [Rivendell]  [Lothlórien]  [Mirkwood]  [Grey Havens]             │
│                                                                    │
│  ┌──────────────────────────────────────────────────────────────┐ │
│  │  ORIGIN INFO                                                  │ │
│  │  Born in the hidden valley of Rivendell...                   │ │
│  │  Starting Zone: Rivendell                                    │ │
│  └──────────────────────────────────────────────────────────────┘ │
└────────────────────────────────────────────────────────────────────┘
```

### Step 3: Appearance
```
┌────────────────────────────────────────────────────────────────────┐
│  ┌──────────────┐    CUSTOMIZE APPEARANCE                         │
│  │              │                                                  │
│  │  [3D Model   │    Face:    [◀] Style 3 of 12 [▶]               │
│  │   Preview]   │    Hair:    [◀] Long Braids   [▶]               │
│  │              │    Color:   [████ Blonde ████]                  │
│  │              │    Eyes:    [◀] Blue          [▶]               │
│  │              │    Height:  [━━━━━●━━━━━━━━━] 85%               │
│  └──────────────┘                                                  │
│                       [Randomize]                                  │
└────────────────────────────────────────────────────────────────────┘
```

### Step 4: Name
```
┌────────────────────────────────────────────────────────────────────┐
│  Enter your character's name:                                      │
│                                                                    │
│  ┌────────────────────────────────────────┐                       │
│  │  Legolas                               │  ✓ Available          │
│  └────────────────────────────────────────┘                       │
│                                                                    │
│  [Generate Random Name]                                            │
│                                                                    │
│  Name must be 3-16 characters, letters only.                      │
└────────────────────────────────────────────────────────────────────┘
```

### Step 5: Confirm
```
┌────────────────────────────────────────────────────────────────────┐
│  REVIEW YOUR CHARACTER                                             │
│                                                                    │
│  ┌──────────────┐    Name: Legolas                                │
│  │              │    Race: Elf                                    │
│  │  [3D Model]  │    Origin: Rivendell                            │
│  │              │                                                  │
│  │              │    Starting Stats:                               │
│  │              │    STR: 10  AGI: 18  INT: 14                    │
│  └──────────────┘    STA: 12  SPI: 16                             │
│                                                                    │
│  ⚠ This cannot be changed after creation.                         │
└────────────────────────────────────────────────────────────────────┘
```

## Data Bindings

| Variable | Type | Source |
|----------|------|--------|
| `$currentStep` | Number | 1-5 |
| `$steps` | List | Step definitions |
| `$characterData` | Object | Accumulated choices |
| `$validation` | Object | Per-step validation |

## Interactions

| Element | Event | Action |
|---------|-------|--------|
| Step circle (complete) | Click | Go to that step |
| `#btn-next` | Click | Advance to next step |
| `#btn-back` | Click | Return to previous step |
| `#btn-cancel` | Click | Confirm cancel modal |
| Final `#btn-next` | Click | Create character |

## States

### Step States
- `complete`: Filled circle, clickable
- `current`: Highlighted, active
- `future`: Empty circle, not clickable
- `error`: Red outline, validation failed

### Navigation States
- Step 1: Back button disabled
- Step 5: Next becomes "Create Character"
- Invalid step: Next button disabled

## Styling Notes

- Step indicator: Centered, horizontal
- Circles: 32px diameter
- Connector lines: 2px, gold when complete
- Current step: Glowing effect
- Content area: Generous padding
- Navigation: Fixed footer position
- Cancel: Left-aligned, danger style
- Back/Next: Right-aligned, grouped
