# HUD: Compass Bar

> Skyrim-style directional compass with markers for quests, POIs, and navigation.

## Context
- **Domain**: World Navigation
- **Spec Reference**: Native Hytale compass integration
- **Type**: HUD Widget
- **Position**: Top-center

## Trigger
- Always visible during gameplay
- Hides during menus/dialogues

## Dimensions
- **Container**: 600px width, 40px height
- **Position**: Centered horizontally, Top: 10px

## ASCII Wireframe

```
┌─────────────────────────────────────────────────────────────────────────────────────────┐
│                                                                                         │
│    W    ·    ·    ·   NW   ·    ·    ·    N    ·    ·    ·   NE   ·    ·    ·    E     │
│                           🏠              |              📍                            │
│                         (120m)                         (45m)                           │
│                                           ▼                                             │
└─────────────────────────────────────────────────────────────────────────────────────────┘

Extended view showing marker movement:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
 S    ·   SE   ·    E    ·   NE   ·    N    ·   NW   ·    W    ·   SW   ·    S    ·   SE
              ⚔️              🏰         |          📍   ★                              
            Enemy          Dungeon               Quest POI                               
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
                                        ▼
                                   (You face here)
```

## Structure

```
div.hud-compass[data-hyui-layer="hud"]
├── div.compass-frame
│   ├── div.compass-fade-left (gradient fade)
│   ├── div.compass-fade-right (gradient fade)
│   │
│   ├── div.compass-track
│   │   └── div.compass-slider[data-rotation="{{$playerYaw}}"]
│   │       │
│   │       ├── div.direction-markers
│   │       │   ├── span.dir-cardinal[data-deg="0"] → "N"
│   │       │   ├── span.dir-ordinal[data-deg="45"] → "NE"
│   │       │   ├── span.dir-cardinal[data-deg="90"] → "E"
│   │       │   ├── span.dir-ordinal[data-deg="135"] → "SE"
│   │       │   ├── span.dir-cardinal[data-deg="180"] → "S"
│   │       │   ├── span.dir-ordinal[data-deg="225"] → "SW"
│   │       │   ├── span.dir-cardinal[data-deg="270"] → "W"
│   │       │   └── span.dir-ordinal[data-deg="315"] → "NW"
│   │       │
│   │       ├── div.tick-marks
│   │       │   └── (tick marks every 15° or 30°)
│   │       │
│   │       └── div.poi-markers
│   │           └── {{#each visibleMarkers}}
│   │               div.compass-marker[data-type="{{$type}}"][data-bearing="{{$bearing}}"]
│   │                   ├── img.marker-icon[src="{{$icon}}"]
│   │                   └── p.marker-distance → "{{$distance}}m"
│   │           {{/each}}
│   │
│   └── div.compass-center
│       └── span.center-indicator → "▼"
```

## Marker Types

| Type | Icon | Color | Priority | Shows Distance |
|------|------|-------|----------|----------------|
| `quest-main` | 📍 | Gold | 1 | Yes |
| `quest-side` | 📍 | Yellow | 2 | Yes |
| `quest-daily` | 📍 | Blue | 3 | Yes |
| `enemy` | ⚔️ | Red | 4 | When < 50m |
| `party-member` | 👤 | Green | 5 | Yes |
| `dungeon` | 🏰 | Purple | 6 | Yes |
| `poi` | ★ | White | 7 | Yes |
| `vendor` | 🏪 | Cyan | 8 | When < 100m |
| `home` | 🏠 | Blue | 9 | Yes |
| `custom-waypoint` | 🎯 | Orange | 10 | Yes |

## Data Bindings

| Variable | Type | Source |
|----------|------|--------|
| `$playerYaw` | Number | Player facing direction (0-360°) |
| `$visibleMarkers` | List | Markers within view range |
| `$visibleMarkers[].type` | String | Marker type |
| `$visibleMarkers[].bearing` | Number | Absolute bearing (0-360°) |
| `$visibleMarkers[].distance` | Number | Distance in meters |
| `$visibleMarkers[].name` | String | POI/Quest name |

## Compass Math

```
Marker Position Calculation:
1. Get player yaw (facing direction): playerYaw
2. Get marker bearing (absolute): markerBearing
3. Calculate relative angle: relativeAngle = markerBearing - playerYaw
4. Normalize to -180 to +180 range
5. Convert to pixel offset: offset = relativeAngle * (compassWidth / visibleDegrees)
6. If |offset| > compassWidth/2: marker is off-screen (hide)
```

## Interactions

| Element | Event | Action |
|---------|-------|--------|
| Marker | Hover | Show tooltip with name |
| Marker | Click | Track/focus that POI |
| Compass | Right-click | Open marker filter menu |

## States

### Normal
- Compass visible
- Markers slide as player rotates

### Combat
- Enemy markers more prominent
- Red tint on compass edge

### Tracking Quest
- Tracked quest marker pulsates
- Other quest markers dimmed

### Indoor/Dungeon
- Compass may show simplified version
- Or switch to dungeon map mode

## Configuration Options

```yaml
compass-config:
  enabled: true
  show-distance: true
  distance-unit: "m"  # or "ft"
  visible-arc: 180    # degrees visible
  marker-filters:
    quests: true
    enemies: true
    pois: true
    party: true
    vendors: false
```

## Styling Notes

- Background: Dark semi-transparent bar
- Cardinal letters: Large (16px), gold color
- Ordinal letters: Smaller (12px), silver color
- Tick marks: Subtle dots between directions
- Markers: 20px icons, float above compass
- Distance text: Small (10px), below marker
- Center indicator: Bright white/gold triangle
- Fade edges: Gradient to transparent at sides
- Smooth rotation: CSS transform for sliding
