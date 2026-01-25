# HUD: Main HUD Container

> Root container for all HUD elements with positioning system including Skyrim-style compass.

## Context
- **Domain**: Core
- **Type**: HUD Container
- **Position**: Full screen overlay

## Trigger
- Always active during gameplay
- Hidden during menus (optional)

## Dimensions
- **Container**: Full viewport (100% × 100%)

## ASCII Wireframe

```
┌──────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                                                                                  │
│   ┌─────────────────────────┐      ┌─────────────────────────────────────┐  ┌─────────────────┐ │
│   │    PLAYER FRAME         │      │            COMPASS BAR              │  │    MINIMAP      │ │
│   │    ████████ HP          │      │   ◄──W────────N────────E──►         │  │  ╭─────────╮   │ │
│   │    ████░░░░ MP          │      │     🏠  ⚔️  📍Quest  ★POI           │  │ ╱           ╲  │ │
│   └─────────────────────────┘      └─────────────────────────────────────┘  │ │    ▲      │ │ │
│                                                                              │ ╲           ╱  │ │
│   ┌─────────────────────────┐   ┌─────────────────────────┐                 │  ╰─────────╯   │ │
│   │    PARTY MEMBER 1       │   │    TARGET FRAME         │                 └─────────────────┘ │
│   ├─────────────────────────┤   │    ████████ HP          │                                     │
│   │    PARTY MEMBER 2       │   └─────────────────────────┘                 ┌─────────────────┐ │
│   ├─────────────────────────┤                                               │  QUEST TRACKER  │ │
│   │    PARTY MEMBER 3       │                                               │  ★ Quest Name   │ │
│   └─────────────────────────┘                                               │    ○ Obj 1      │ │
│                                                                              │    ● Obj 2 ✓    │ │
│                                                                              └─────────────────┘ │
│                                                                                                  │
│                                                                                                  │
│                                                                                                  │
│                                                                                                  │
│                              ┌─────────────────────────────────────────────┐                    │
│                              │              CONTEXTUAL HUD                 │                    │
│                              │         (Mount/Combat/Interaction)          │                    │
│                              └─────────────────────────────────────────────┘                    │
│                                                                                                  │
│   ┌─────────────────────────────────────────┐    ┌──────────────────────────────────────────┐   │
│   │              CHAT                        │    │  [1][2][3][4][5][6][7][8][9][0][-][=]   │   │
│   │   [General] Message...                   │    │         PRIMARY ACTION BAR               │   │
│   │   [Party] Message...                     │    │     ████ HP          ████ MP            │   │
│   └─────────────────────────────────────────┘    └──────────────────────────────────────────┘   │
│                                                                                                  │
└──────────────────────────────────────────────────────────────────────────────────────────────────┘
```

## Compass Bar (Skyrim-style)

```
┌─────────────────────────────────────────────────────────────────────────────────────┐
│                                                                                     │
│        W          ·    ·    ·   NW   ·    ·    ·    N    ·    ·    ·   NE   ·      │
│                              🏠        ⚔️         |         📍Quest               │
│                            Home      Enemy      Center     Objective               │
│                                                   ▼                                 │
└─────────────────────────────────────────────────────────────────────────────────────┘

Marker Types:
| = Center indicator (player facing direction)
🏠 = Home/Waypoint
⚔️ = Enemy/Combat
📍 = Quest Objective
★ = Point of Interest
🏰 = Dungeon entrance
🏪 = Vendor
👤 = NPC
```

## HUD Layer Positions

| Layer | Position | Z-Index | Contents |
|-------|----------|---------|----------|
| `top-left` | (20, 20) | 100 | Player frame, Party frames |
| `top-center` | (center, 10) | 100 | **Compass bar** |
| `top-center-below` | (center, 60) | 100 | Target frame |
| `top-right` | (right-20, 20) | 100 | Minimap, Quest tracker |
| `center` | (center, center) | 200 | Contextual HUDs |
| `bottom-left` | (20, bottom-100) | 100 | Chat widget |
| `bottom-center` | (center, bottom-20) | 100 | Action bar(s), Resource bars |
| `bottom-right` | (right-20, bottom-20) | 100 | XP bar, Buffs |
| `overlay` | Full screen | 300 | Notifications, Alerts |

## Structure

```
div.hud-main-container[data-hyui-layer="root"]
│
├── div.hud-layer.top-left
│   ├── widget-player-frame
│   └── widget-party-frames
│
├── div.hud-layer.top-center
│   └── widget-compass ← Skyrim-style compass bar
│       ├── div.compass-track
│       │   └── div.compass-slider[style="transform: translateX({{$rotation}})"]
│       │       ├── span.direction-marker.cardinal[data-dir="N"] → "N"
│       │       ├── span.direction-marker.cardinal[data-dir="E"] → "E"
│       │       ├── span.direction-marker.cardinal[data-dir="S"] → "S"
│       │       ├── span.direction-marker.cardinal[data-dir="W"] → "W"
│       │       ├── span.direction-marker.ordinal[data-dir="NE"] → "NE"
│       │       ├── span.direction-marker.ordinal[data-dir="SE"] → "SE"
│       │       ├── span.direction-marker.ordinal[data-dir="SW"] → "SW"
│       │       ├── span.direction-marker.ordinal[data-dir="NW"] → "NW"
│       │       └── {{#each markers}}
│       │           span.compass-marker[data-type="{{$type}}"][style="left: {{$position}}"]
│       │       {{/each}}
│       └── div.compass-center-indicator → "▼"
│
├── div.hud-layer.top-center-below
│   └── widget-target-frame
│
├── div.hud-layer.top-right
│   ├── widget-minimap
│   └── widget-quest-tracker
│
├── div.hud-layer.center (contextual)
│   ├── widget-mount-hud (when mounted)
│   ├── widget-mount-summon-radial (when summoning mount - Z key)
│   ├── widget-interaction-prompt (when near interactable)
│   └── widget-loot-window (when looting)
│
├── div.hud-layer.bottom-left
│   └── widget-chat
│
├── div.hud-layer.bottom-center
│   ├── widget-secondary-toolbar (if enabled)
│   └── widget-action-bar
│
├── div.hud-layer.bottom-right
│   ├── widget-xp-bar
│   └── widget-buff-bar
│
└── div.hud-layer.overlay
    └── widget-notification-area
```

## Compass Marker Types

| Type | Icon | Shows When |
|------|------|------------|
| `quest` | 📍 | Active quest objective |
| `poi` | ★ | Discovered point of interest |
| `enemy` | ⚔️ | Hostile in combat range |
| `home` | 🏠 | Player housing waypoint |
| `dungeon` | 🏰 | Dungeon entrance nearby |
| `vendor` | 🏪 | Shop nearby |
| `party` | 👥 | Party member |
| `custom` | 🎯 | Custom waypoint |

## HUD Configuration

```yaml
# User preferences for HUD customization
hud-config:
  scale: 1.0           # Global UI scale (0.75 - 1.5)
  opacity: 0.85        # Background opacity
  
  layers:
    compass:
      enabled: true
      position: top-center
      width: 600
      show-distance: true
      marker-filters:
        quests: true
        enemies: true
        pois: true
        party: true
        vendors: false
    
    minimap:
      enabled: true
      position: top-right
      size: 200
    
    quest-tracker:
      enabled: true
      position: top-right
      max-quests: 5
    
    action-bar:
      enabled: true
      show-keybinds: true
      show-cooldowns: true
    
    chat:
      enabled: true
      position: bottom-left
      height: 250
      fade-timeout: 30
```

## Visibility Rules

| Widget | Show When | Hide When |
|--------|-----------|-----------|
| Compass | Always | In menus |
| Player Frame | Always | Never |
| Target Frame | Has target | No target |
| Party Frames | In party | Solo |
| Mount HUD | Mounted | Dismounted |
| Mount Summon Radial | Holding Z key | Released/Cancelled |
| Combat frames | In combat | Out of combat (fade) |
| Dialogue HUD | Talking to NPC | Dialogue ends |
| Quest Tracker | Has tracked quests | None tracked |

## Interactions

| Element | Event | Action |
|---------|-------|--------|
| Compass marker | Hover | Show tooltip with name/distance |
| Compass marker | Click | Set as tracked |
| Any HUD | Alt+Drag | Reposition (in edit mode) |
| HUD edit mode | Ctrl+U | Toggle |
| HUD widget | Right-click | Widget options |
| Escape | Press | Close top modal |
| Hold Z | Press | Open mount summon radial |

## States

### Normal Gameplay
- Compass visible at top center
- All standard HUDs visible
- Contextual HUDs as needed

### Combat
- Enemy markers on compass
- Combat frames prominent
- Action bar highlighted
- Target frame active

### Menu Open
- Compass hidden or dimmed
- HUDs dimmed or hidden
- Focus on menu page

### Edit Mode
- All HUDs show move handles
- Grid overlay for alignment
- Save/Cancel buttons

## Styling Notes

- Compass: Semi-transparent dark bar, 600px wide
- Cardinal directions: Larger text (N, S, E, W) in gold
- Ordinal directions: Smaller text (NE, SE, etc.) in silver
- Center indicator: Bright white/gold triangle
- Markers: 20px icons sliding on compass
- All widgets use consistent dark theme
- Semi-transparent backgrounds
- Gold/parchment accents
- Scale uniformly with ui-scale
- Respect safe zones for notch/etc
- Layer z-indexes prevent overlap issues
