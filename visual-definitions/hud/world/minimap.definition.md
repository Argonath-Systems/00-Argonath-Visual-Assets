# HUD: Minimap

> World minimap with markers and zone info.

## Context
- **Domain**: 08-World
- **Spec Reference**: `08-World/09-mount-system.md` (navigation)
- **Type**: HUD Widget
- **Position**: Top-right corner

## Trigger
- Always visible (can be toggled)

## Dimensions
- **Container**: 200px × 200px (circular)
- **Position**: Right: 20px, Top: 20px

## ASCII Wireframe

```
              ┌─────────────────────────────┐
              │  THE SHIRE - Hobbiton       │
              ├─────────────────────────────┤
              │         N                   │
              │         ▲                   │
              │    ╭─────────────────╮      │
              │   ╱   ●              ╲     │
              │  │  Q ■               │    │
              │  │        ▲           │    │
              │  │       YOU     ★    │    │
              │  │                    │    │
              │   ╲    ⚔   NPC ●    ╱     │
              │    ╰─────────────────╯      │
              │                             │
              │  [−] [+]  Coords: 145, -32  │
              └─────────────────────────────┘

Markers:
▲ = Player (with facing direction)
● = Quest objectives
■ = Quest givers
★ = Points of interest
⚔ = Enemies/Combat
NPC = Named NPCs
```

## Structure

```
div.hud-minimap[data-hyui-layer="hud"]
├── div.minimap-header
│   └── p.zone-name → "{{$zoneName}} - {{$subZone}}"
│
├── div.minimap-container
│   ├── div.compass-indicator
│   │   └── p → "N" (with arrow)
│   ├── div.minimap-canvas
│   │   ├── img.map-texture (rotates with player)
│   │   └── div.marker-layer
│   │       ├── div.player-marker → "▲"
│   │       └── {{#each markers}}
│   │           div.map-marker[data-type="{{$type}}"]
│   │               └── img[src="{{$icon}}"]
│   │       {{/each}}
│   └── div.minimap-border (circular frame)
│
└── div.minimap-footer
    ├── div.zoom-controls
    │   ├── button.zoom-out → "−"
    │   └── button.zoom-in → "+"
    └── p.coordinates → "{{$playerX}}, {{$playerZ}}"
```

## Marker Types

| Type | Icon | Color | Purpose |
|------|------|-------|---------|
| quest-objective | ● | Yellow | Active quest targets |
| quest-giver | ■ | Yellow | Quest NPCs |
| quest-turnin | ■ | Yellow (?) | Complete quests |
| poi | ★ | Blue | Points of interest |
| party-member | ◆ | Green | Party members |
| enemy | ⚔ | Red | Hostile targets |
| npc | ○ | White | Friendly NPCs |
| waypoint | 🎯 | Gold | Custom waypoint |

## Components Used

| Component | Count | Purpose |
|-----------|-------|---------|
| `widget-map-marker` | N | Map markers |
| `c-button` | 2 | Zoom controls |

## Data Bindings

| Variable | Type | Source |
|----------|------|--------|
| `$zoneName` | String | LocationService |
| `$subZone` | String | LocationService |
| `$playerX` | Number | Player position |
| `$playerZ` | Number | Player position |
| `$playerRotation` | Number | Facing direction |
| `$markers` | List | MarkerService |
| `$zoomLevel` | Number | 1-5 |

## Interactions

| Element | Event | Action |
|---------|-------|--------|
| Minimap | Click | Ping location |
| Minimap | Right-click | Set waypoint |
| Minimap | Scroll | Zoom in/out |
| Marker | Hover | Show tooltip |
| Marker | Click | Track/focus |
| `+`/`-` buttons | Click | Zoom |
| Minimap | Double-click | Open world map |

## States

### Normal
- Map visible with current area
- Markers shown

### Combat
- Red border pulse
- Enemy markers prominent

### Dungeon/Instance
- Different map style
- Party markers emphasized

### No Map Data
- Fog of war
- "Unexplored" indicator

## Styling Notes

- Container: Circular with ornate border
- Background: Dark with map texture
- Player marker: Bright triangle with direction
- Quest markers: Glowing yellow
- Compass: "N" indicator always visible
- Zoom: 5 levels (25m to 200m radius)
- Coordinates: Small text, bottom
- Zone name: Elegant fantasy font
- Border: Gold/bronze frame
