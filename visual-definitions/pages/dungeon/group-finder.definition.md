# Page: Group Finder

> LFG tool for dungeons and raids with role selection.

## Context
- **Domain**: 06-Dungeons-Raids
- **Spec Reference**: `06-Dungeons-Raids/19-dungeon-raid-system.md`
- **Type**: Page
- **Layout**: `layout-tabbed-page`

## Trigger
- `Shift+I` key (default keybind)
- Social panel → LFG tab → "Open Group Finder"

## Dimensions
- **Container**: 700px width, 550px height

## ASCII Wireframe

```
┌────────────────────────────────────────────────────────────────────────────────┐
│░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│
│░░┌──────────────────────────────────────────────────────────────────────────┐░░│
│░░│                            GROUP FINDER                                  │░░│
│░░├──────────────────────────────────────────────────────────────────────────┤░░│
│░░│  [Find Group]  [Create Group]  [My Applications (2)]                    │░░│
│░░├──────────────────────────────────────────────────────────────────────────┤░░│
│░░│                                                                          │░░│
│░░│  YOUR ROLES        CONTENT TYPE                                          │░░│
│░░│  [🛡Tank] [💚Healer] [⚔DPS]     [Dungeons ▼] [All Difficulties ▼]       │░░│
│░░│                                                                          │░░│
│░░│  ┌─────────────────────────────────────────────────────────────────────┐ │░░│
│░░│  │ CONTENT           LEADER      ROLES         ILVL    STATUS          │ │░░│
│░░│  ├─────────────────────────────────────────────────────────────────────┤ │░░│
│░░│  │ Moria Depths      Gandalf     🛡💚⚔⚔⚔      45+     2/5 [Apply]     │ │░░│
│░░│  │ Normal                        ✓ ✓ ✗ ✗ ✗                             │ │░░│
│░░│  ├─────────────────────────────────────────────────────────────────────┤ │░░│
│░░│  │ Isengard Tower    Theoden     🛡💚⚔⚔⚔      50+     4/5 [Apply]     │ │░░│
│░░│  │ Heroic                        ✓ ✓ ✓ ✓ ✗                             │ │░░│
│░░│  ├─────────────────────────────────────────────────────────────────────┤ │░░│
│░░│  │ Helm's Deep       Aragorn     🛡🛡💚💚💚     55+     8/10 [Apply]   │ │░░│
│░░│  │ Raid (10)         ⚔⚔⚔⚔⚔      ✓ ✗ ✓ ✓ ✗                             │ │░░│
│░░│  ├─────────────────────────────────────────────────────────────────────┤ │░░│
│░░│  │ Barad-dûr         Elrond      🛡🛡💚💚💚     60+    15/20 [Apply]   │ │░░│
│░░│  │ Raid (20)         💚⚔⚔⚔⚔⚔     ✓ ✓ ✗ ✗ ✗                             │ │░░│
│░░│  │                   ⚔⚔⚔⚔⚔⚔⚔                                           │ │░░│
│░░│  └─────────────────────────────────────────────────────────────────────┘ │░░│
│░░│                                                                          │░░│
│░░│  Page: [< 1 2 3 >]    Refresh: Auto (30s)                [Manual Refresh]│░░│
│░░│                                                                          │░░│
│░░└──────────────────────────────────────────────────────────────────────────┘░░│
└────────────────────────────────────────────────────────────────────────────────┘
```

## ASCII Wireframe (Create Group Tab)

```
┌──────────────────────────────────────────────────────────────────────────────┐
│  [Find Group]  [Create Group]  [My Applications (2)]                        │
├──────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│  CREATE NEW GROUP                                                           │
│  ═══════════════════════════════════════════════════════════════════════    │
│                                                                              │
│  Content: [Select Dungeon/Raid ▼]                                           │
│                                                                              │
│  Difficulty: [Normal ▼]                                                     │
│                                                                              │
│  Minimum Item Level: [45    ]                                               │
│                                                                              │
│  Description: [______________________________________]                      │
│               [______________________________________]                      │
│                                                                              │
│  REQUIRED ROLES                                                             │
│  ─────────────────────────────────────────────────────────────────────────  │
│                                                                              │
│  🛡 Tanks:   [1 ▼]       You are: [🛡 Tank ▼]                               │
│  💚 Healers: [1 ▼]                                                          │
│  ⚔ DPS:     [3 ▼]                                                          │
│                                                                              │
│  ─────────────────────────────────────────────────────────────────────────  │
│                                                                              │
│                              [Cancel]    [Create & List Group]              │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

## Structure

```
page-overlay
└── container.group-finder-page
    ├── container-title → "GROUP FINDER"
    └── container-contents
        ├── nav.tabs#lfg-tabs
        │   data-tabs="find:Find Group:find-content,
        │              create:Create Group:create-content,
        │              applications:My Applications ({{$appCount}}):apps-content"
        │
        ├── div.tab-content#find-content
        │   ├── div.role-filter
        │   │   ├── div.your-roles
        │   │   │   ├── label → "YOUR ROLES"
        │   │   │   ├── button.role-btn[data-role="tank"] → "🛡 Tank"
        │   │   │   ├── button.role-btn[data-role="healer"] → "💚 Healer"
        │   │   │   └── button.role-btn[data-role="dps"] → "⚔ DPS"
        │   │   └── div.content-filter
        │   │       ├── select#content-type
        │   │       └── select#difficulty
        │   ├── div.group-list
        │   │   ├── div.list-header
        │   │   └── div.list-body
        │   │       └── {{#each groups}}
        │   │           widget-group-listing
        │   │       {{/each}}
        │   └── div.list-footer
        │       ├── widget-pagination
        │       └── button#btn-refresh → "Manual Refresh"
        │
        ├── div.tab-content#create-content
        │   ├── div.create-form
        │   │   ├── c-form-field → Content selector
        │   │   ├── c-form-field → Difficulty
        │   │   ├── c-form-field → Min Item Level
        │   │   ├── c-form-field → Description (textarea)
        │   │   └── div.role-requirements
        │   │       ├── c-form-field → Tanks needed
        │   │       ├── c-form-field → Healers needed
        │   │       ├── c-form-field → DPS needed
        │   │       └── c-dropdown → Your role
        │   └── div.create-actions
        │       ├── button#btn-cancel → "Cancel"
        │       └── button#btn-create → "Create & List Group"
        │
        └── div.tab-content#apps-content
            └── (list of pending applications)
```

## Components Used

| Component | Count | Purpose |
|-----------|-------|---------|
| `c-tab-nav` | 1 | Tab switching |
| `widget-group-listing` | N | Group entries |
| `widget-role-selector` | 1 | Role checkboxes |
| `widget-pagination` | 1 | Page navigation |
| `c-dropdown` | 5+ | Filters, selectors |
| `c-input` | 2+ | Item level, description |
| `c-button` | 5+ | Role toggles, actions |

## Group Listing Widget

```
┌─────────────────────────────────────────────────────────────────────┐
│ Dungeon Name        Leader      Roles          iLvl    X/Y [Apply] │
│ Difficulty                      🛡💚⚔⚔⚔                            │
│                                 ✓ ✓ ✗ ✗ ✗      (filled/needed)     │
└─────────────────────────────────────────────────────────────────────┘

✓ = Role filled
✗ = Role needed (available to apply for)
```

## Data Bindings

| Variable | Type | Source |
|----------|------|--------|
| `$groups` | List | GroupFinderService |
| `$selectedRoles` | List | User selection |
| `$appCount` | Number | Pending applications |
| `$applications` | List | User's applications |
| `$contentTypes` | List | Dungeons, Raids |
| `$difficulties` | List | Normal, Heroic, etc. |

## Interactions

| Element | Event | Action |
|---------|-------|--------|
| Role buttons | Click | Toggle role filter |
| Group [Apply] | Click | Send application |
| Filters | Change | Filter groups |
| `#btn-create` | Click | Create and list group |
| Application row | Cancel | Withdraw application |

## States

### No Groups Found
- Empty state message
- Suggest creating group

### Applied
- [Apply] becomes [Applied ✓]
- Cannot re-apply

### Group Full
- [Apply] disabled
- "Full" indicator

### Leader View (My Group)
- See applicants list
- Accept/Decline buttons

## Styling Notes

- Role icons: Colored emoji or custom icons
- Tank: Blue shield
- Healer: Green heart/cross
- DPS: Red sword
- Filled roles: Bright color
- Needed roles: Grayed/outlined
- Difficulty badges: Colored (Normal=green, Heroic=purple)
- Item level: Yellow/gold text
