# Page: Skill Tree

> Path of Exile-style passive skill tree for character progression.

## Context
- **Domain**: 07-Combat
- **Spec Reference**: `07-Combat/SM-09-passive-skill-tree.md`
- **Type**: Page
- **Layout**: Custom (Canvas with pan/zoom)

## Trigger
- `P` key (default keybind)
- Character panel → Skills

## Dimensions
- **Container**: Full screen (95% × 90%)
- **Canvas**: Virtual 4000×4000 (zoomable)

## ASCII Wireframe

```
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                              PASSIVE SKILL TREE                              [X]       │
├────────────────────────────────────────────────────────────────────────────────────────┤
│ Points: 45 Available  │  Zoom: [−][100%][+]  │  [Reset View]  │  [Search: ____]       │
├────────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                        │
│                           ○───○───○                                                    │
│                          /         \                                                   │
│                    ○────●───○       ○────○                                             │
│                   /      \   \     /      \                                            │
│              ○───●        ●───●───●        ○───○                                       │
│             /     \      /         \      /                                            │
│        ○───○       ●────●    ★      ●────●       ○───○                                 │
│       /           /      \  START  /      \           \                                │
│      ○       ○───●        ●───●───●        ●───○       ○                               │
│       \     /     \      /         \      /     \     /                                │
│        ○───○       ●────●           ●────●       ○───○                                 │
│                   /      \         /      \                                            │
│              ○───●        ○───○───○        ●───○                                       │
│                   \              /        /                                            │
│                    ○────○───○───○────○───○                                             │
│                              \                                                         │
│                               ◆ KEYSTONE                                               │
│                         "Iron Will"                                                    │
│                                                                                        │
│                                                                                        │
├────────────────────────────────────────────────────────────────────────────────────────┤
│  SELECTED: Strength +10           Path Cost: 3 points        [Allocate]  [Undo Last]  │
│  "Increases physical damage and carrying capacity"                                     │
└────────────────────────────────────────────────────────────────────────────────────────┘

Legend:
★ = Start node (race-specific)
● = Allocated node
○ = Available node
◇ = Notable node (major bonus)
◆ = Keystone node (build-defining)
─ = Connection path
```

## Structure

```
page-overlay
└── container.skill-tree-page.fullscreen
    ├── container-title
    │   ├── p → "PASSIVE SKILL TREE"
    │   └── button.close-btn → "×"
    │
    └── container-contents
        ├── div.tree-toolbar
        │   ├── p.points-available → "Points: {{$availablePoints}} Available"
        │   ├── div.zoom-controls
        │   │   ├── button#zoom-out → "−"
        │   │   ├── p.zoom-level → "{{$zoom}}%"
        │   │   └── button#zoom-in → "+"
        │   ├── button#btn-reset-view → "Reset View"
        │   └── input#search-nodes.c-input.search
        │
        ├── div.tree-canvas-container
        │   └── div.tree-canvas
        │       └── (dynamically rendered SVG/canvas of nodes)
        │       └── {{#each nodes}}
        │           div.skill-node[data-id="{{$id}}"][data-state="{{$state}}"]
        │               └── img.node-icon[src="{{$icon}}"]
        │       {{/each}}
        │
        └── div.tree-footer
            ├── div.selected-info
            │   ├── p.node-name → "SELECTED: {{$selected.name}}"
            │   ├── p.node-desc → "{{$selected.description}}"
            │   └── p.path-cost → "Path Cost: {{$pathCost}} points"
            └── div.tree-actions
                ├── button#btn-allocate → "Allocate"
                └── button#btn-undo → "Undo Last"
```

## Node Types

| Type | Shape | Size | Purpose |
|------|-------|------|---------|
| Start | Star | Large | Race starting point |
| Minor | Circle | Small | +10 stat nodes |
| Notable | Diamond | Medium | Named bonuses |
| Keystone | Large Diamond | Large | Build-defining |

## Node States

| State | Visual | Interactable |
|-------|--------|--------------|
| `locked` | Dark, grayed | No |
| `available` | Dim, outlined | Yes |
| `allocated` | Bright, filled | Yes (if respec) |
| `pathed` | Highlighted path | Preview |
| `searched` | Glowing | Focus |

## Components Used

| Component | Count | Purpose |
|-----------|-------|---------|
| Custom canvas | 1 | Node rendering |
| `c-button` | 5 | Zoom, actions |
| `c-input` | 1 | Search |
| `c-label` | Multiple | Info display |

## Data Bindings

| Variable | Type | Source |
|----------|------|--------|
| `$nodes` | List | SkillTreeConfig |
| `$allocatedNodes` | Set | Player data |
| `$availablePoints` | Number | Computed |
| `$selected` | Object | Hovered/clicked node |
| `$pathCost` | Number | Cost to reach selected |
| `$zoom` | Number | 50-200% |
| `$panOffset` | Object | {x, y} |

## Interactions

| Element | Event | Action |
|---------|-------|--------|
| Canvas | Drag | Pan view |
| Canvas | Scroll | Zoom in/out |
| Node | Hover | Show tooltip, highlight path |
| Node | Click | Select node |
| Node | Right-click | Quick allocate (if able) |
| `#btn-allocate` | Click | Spend points on path |
| `#btn-undo` | Click | Refund last allocation |
| `#search-nodes` | Input | Highlight matching nodes |

## States

### No Points
- Allocate button disabled
- "No points available" message

### Path Preview
- Hovering shows path from allocated to target
- Path cost displayed
- Intermediate nodes highlighted

### Allocated
- Node filled with color
- Cannot deallocate without respec item

### Search Active
- Matching nodes glow
- Non-matching nodes dimmed
- Count shown: "Found: X nodes"

## Styling Notes

- Canvas background: Very dark, starfield-like
- Node connections: Thin lines, glow when pathed
- Minor nodes: 24px circles
- Notable nodes: 32px diamonds
- Keystone nodes: 48px ornate diamonds
- Allocated: Bright gold fill
- Available: Blue outline
- Locked: Gray, 50% opacity
- Path highlight: Golden line, animated flow
- Tooltip: Dark panel with stats
