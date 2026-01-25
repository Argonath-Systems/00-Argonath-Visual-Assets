# Page: Quest Designer (Admin Tool)

> Visual node-based quest editor for administrators to create and edit quests.

## Context
- **Domain**: 05-Quests
- **Spec Reference**: `05-Quests/SM-20-quest-designer.md`
- **Type**: Page (Admin)
- **Layout**: Custom (canvas-based)

## Trigger
- Admin command `/quest-designer`
- Admin menu → Quest Designer

## Dimensions
- **Container**: Full screen (95% × 90%)

## ASCII Wireframe

```
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                              QUEST DESIGNER - "A Knife in the Dark"              [X]   │
├────────────────────────────────────────────────────────────────────────────────────────┤
│ [New] [Save] [Load] [Export] [Test]     │ Zoom: [−][100%][+]  │ Grid: [●]  Snap: [●]  │
├───────────────┬────────────────────────────────────────────────────┬───────────────────┤
│               │                                                    │                   │
│  NODE PALETTE │              QUEST FLOW CANVAS                     │  PROPERTIES       │
│               │                                                    │                   │
│  ┌─────────┐  │    ┌─────────┐      ┌─────────┐                   │  Node: Objective  │
│  │ Start   │  │    │  START  │─────▶│Objective│                   │  ───────────────  │
│  └─────────┘  │    └─────────┘      │  Talk   │                   │  ID: obj_001      │
│  ┌─────────┐  │                     │ Strider │──┐                │                   │
│  │Objective│  │                     └─────────┘  │                │  Type:            │
│  └─────────┘  │                                  │                │  [Talk ▼]         │
│  ┌─────────┐  │                     ┌─────────┐  │                │                   │
│  │ Branch  │  │                     │Objective│◀─┘                │  Target NPC:      │
│  └─────────┘  │                     │ Gather  │                   │  [Strider ▼]      │
│  ┌─────────┐  │                     │ 5 Items │───┐               │                   │
│  │ Reward  │  │                     └─────────┘   │               │  Count: [1    ]   │
│  └─────────┘  │                                   │               │                   │
│  ┌─────────┐  │    ┌─────────┐      ┌─────────┐   │               │  On Complete:     │
│  │  End    │  │    │ Branch  │◀─────│Objective│◀──┘               │  [Trigger: ▼]     │
│  └─────────┘  │    │ Choice  │      │ Reach   │                   │                   │
│  ┌─────────┐  │    └────┬────┘      │Location │                   │  ─────────────    │
│  │ Event   │  │         │           └─────────┘                   │  [Delete Node]    │
│  └─────────┘  │    ┌────┴────┐                                    │                   │
│               │    ▼         ▼                                    │                   │
│  ───────────  │  ┌────┐   ┌────┐     ┌─────────┐                  │  VALIDATION       │
│  Drag to add  │  │Good│   │Evil│────▶│  END    │                  │  ✓ No errors      │
│               │  │End │   │End │     │ Reward  │                  │  ⚠ 1 warning      │
│               │  └────┘   └────┘     └─────────┘                  │                   │
│               │                                                    │                   │
├───────────────┴────────────────────────────────────────────────────┴───────────────────┤
│  Quest ID: knife_in_dark  │  Category: Main Story  │  Level: 10-15  │  Status: Draft  │
└────────────────────────────────────────────────────────────────────────────────────────┘
```

## Structure

```
page-overlay
└── container.quest-designer-page.fullscreen
    ├── container-title
    │   ├── p.title → "QUEST DESIGNER"
    │   ├── p.quest-name → "- {{$questName}}"
    │   └── button.close-btn → "×"
    │
    └── container-contents
        ├── div.toolbar
        │   ├── div.toolbar-actions
        │   │   ├── button#btn-new → "New"
        │   │   ├── button#btn-save → "Save"
        │   │   ├── button#btn-load → "Load"
        │   │   ├── button#btn-export → "Export"
        │   │   └── button#btn-test → "Test"
        │   └── div.toolbar-view
        │       ├── button#zoom-out → "−"
        │       ├── p.zoom-level → "{{$zoom}}%"
        │       ├── button#zoom-in → "+"
        │       ├── input#grid-toggle[type="checkbox"]
        │       └── input#snap-toggle[type="checkbox"]
        │
        ├── div.designer-body
        │   ├── div.node-palette
        │   │   ├── p.palette-title → "NODE PALETTE"
        │   │   └── div.palette-nodes
        │   │       ├── div.palette-node[data-type="start"] → "Start"
        │   │       ├── div.palette-node[data-type="objective"] → "Objective"
        │   │       ├── div.palette-node[data-type="branch"] → "Branch"
        │   │       ├── div.palette-node[data-type="reward"] → "Reward"
        │   │       ├── div.palette-node[data-type="end"] → "End"
        │   │       └── div.palette-node[data-type="event"] → "Event"
        │   │
        │   ├── div.canvas-container
        │   │   └── div.quest-canvas
        │   │       └── (dynamically rendered nodes and connections)
        │   │
        │   └── div.properties-panel
        │       ├── p.panel-title → "PROPERTIES"
        │       ├── div.node-properties
        │       │   └── (dynamic form based on selected node)
        │       └── div.validation-status
        │           └── (errors and warnings list)
        │
        └── div.designer-footer
            ├── p → "Quest ID: {{$questId}}"
            ├── p → "Category: {{$category}}"
            ├── p → "Level: {{$levelRange}}"
            └── p → "Status: {{$status}}"
```

## Node Types

| Type | Inputs | Outputs | Purpose |
|------|--------|---------|---------|
| Start | 0 | 1 | Quest entry point |
| Objective | 1 | 1 | Task to complete |
| Branch | 1 | N | Choice/condition split |
| Reward | 1 | 1 | Grant rewards |
| Event | 1 | 1 | Trigger game event |
| End | 1 | 0 | Quest completion |

## Components Used

| Component | Count | Purpose |
|-----------|-------|---------|
| `c-button` | 10+ | Toolbar, actions |
| `c-checkbox` | 2 | Grid, snap toggles |
| `c-input` | 5+ | Property fields |
| `c-dropdown` | 5+ | Type selectors |
| Custom canvas | 1 | Node rendering |

## Data Bindings

| Variable | Type | Source |
|----------|------|--------|
| `$questId` | String | Quest definition |
| `$questName` | String | Editable |
| `$nodes` | List | Canvas nodes |
| `$connections` | List | Node links |
| `$selectedNode` | Object | Currently selected |
| `$zoom` | Number | Canvas zoom level |
| `$validationErrors` | List | Validation results |

## Interactions

| Element | Event | Action |
|---------|-------|--------|
| Palette node | Drag | Create new node |
| Canvas node | Click | Select, show properties |
| Canvas node | Drag | Move node |
| Node output | Drag | Create connection |
| Connection | Click | Select connection |
| Delete key | Press | Remove selected |
| `#btn-save` | Click | Save to server |
| `#btn-test` | Click | Start test playthrough |

## States

### Empty Canvas
- Only Start node present
- "Drag nodes from palette"

### Node Selected
- Properties panel populated
- Node highlighted

### Invalid Quest
- Validation errors shown
- Save button disabled

### Testing
- Canvas locked
- Test overlay visible

## Styling Notes

- Canvas background: Grid pattern on `--bg-panel-dark`
- Nodes: Rounded rectangles with type-specific colors
- Connections: Bezier curves, white/gray
- Selected: Gold border
- Invalid nodes: Red border
- Palette: Vertical list, draggable items
- Properties: Form layout with labels
