# HUD: Mount Summon Radial

> Radial/wheel menu for quick mount selection and summoning.

## Context
- **Domain**: World / Mounts
- **Spec Reference**: `08-World/09-mount-system.md`
- **Type**: HUD Widget (Contextual)
- **Position**: Screen center

## Trigger
- Hold `Z` key (summon mount keybind)
- Release to summon selected mount
- Or click to confirm

## Dimensions
- **Container**: 400px × 400px (circular)
- **Position**: Screen center

## ASCII Wireframe

```
                              MOUNT SELECTION
                              
                                    ▲
                              ┌───────────┐
                              │  Gwaihir  │
                              │   Eagle   │
                              └─────┬─────┘
                                    │
                    ┌───────────┐   │   ┌───────────┐
                    │  Arod     │   │   │ Hasufel   │
                    │  Horse    ├───┼───┤  Horse    │
                    └───────────┘   │   └───────────┘
                           ╲        │        ╱
                            ╲       │       ╱
                             ╲      │      ╱
               ┌───────────┐  ╲     │     ╱  ┌───────────┐
               │  Bill     │   ╲    │    ╱   │  Warg     │
               │  Pony     ├────────●────────┤  (Combat) │
               └───────────┘   ╱    │    ╲   └───────────┘
                             ╱      │      ╲
                            ╱       │       ╲
                           ╱        │        ╲
                    ┌───────────┐   │   ┌───────────┐
                    │ Mirkwood  │   │   │ Shadowfax │
                    │   Elk     ├───┼───┤★ FAVORITE │
                    └───────────┘   │   └───────────┘
                                    │
                              ┌─────┴─────┐
                              │ Rohan     │
                              │ Steed     │
                              └───────────┘
                                    ▼

                    [Release to summon]  [ESC to cancel]

Center shows: Currently selected mount preview
★ = Favorite/Default mount
Highlighted segment = Mouse hover or stick direction
```

## ASCII Wireframe (Compact - 4 slots)

```
                    ┌─────────────────────────┐
                    │        Gwaihir          │
                    │       ╱      ╲          │
                    │      ╱   ▲    ╲         │
                    │     ╱    │     ╲        │
            ┌───────┤ ◄──│  ●  │──► Shadowfax│
            │ Bill  │     ╲    │     ╱        │
            │       │      ╲   ▼    ╱         │
            │       │       ╲      ╱          │
                    │        Arod             │
                    └─────────────────────────┘

        Simple 4-direction selection for fewer mounts
```

## Structure

```
div.hud-mount-radial[data-hyui-layer="modal"]
├── div.radial-background (darkened screen overlay)
│
├── div.radial-container
│   ├── div.radial-ring
│   │   └── {{#each favoriteMounts}}
│   │       div.radial-segment[data-index="{{$index}}"][data-selected="{{$isSelected}}"]
│   │           ├── div.segment-highlight
│   │           ├── img.mount-icon[src="{{$icon}}"]
│   │           ├── p.mount-name → "{{$name}}"
│   │           └── span.mount-type-badge → "{{$type}}"
│   │   {{/each}}
│   │
│   ├── div.radial-center
│   │   ├── img.selected-mount-preview[src="{{$selected.preview}}"]
│   │   ├── p.selected-mount-name → "{{$selected.name}}"
│   │   └── p.selected-mount-stats → "Speed: +{{$selected.speed}}%"
│   │
│   └── div.radial-pointer
│       └── (directional indicator based on input)
│
└── div.radial-instructions
    ├── p → "[Release to summon]"
    └── p → "[ESC to cancel]"
```

## Radial Segment Layout

| Slots | Layout |
|-------|--------|
| 1-4 | Cross pattern (up/right/down/left) |
| 5-6 | Hexagonal |
| 7-8 | Octagonal |
| 9+ | Full circle with smaller segments |

## Components Used

| Component | Count | Purpose |
|-----------|-------|---------|
| `widget-radial-segment` | 4-8 | Mount options |
| `c-image` | Multiple | Mount icons/previews |

## Data Bindings

| Variable | Type | Source |
|----------|------|--------|
| `$favoriteMounts` | List | Player's favorite mounts (max 8) |
| `$favoriteMounts[].icon` | String | Mount icon |
| `$favoriteMounts[].name` | String | Mount name |
| `$favoriteMounts[].type` | String | ground/flying/swimming |
| `$selected` | Object | Currently highlighted mount |
| `$lastUsed` | Object | Previously summoned mount |

## Interactions

| Element | Event | Action |
|---------|-------|--------|
| Hold `Z` | Press | Open radial |
| Mouse move | While held | Highlight segment |
| Gamepad stick | While held | Highlight segment |
| Release `Z` | Release | Summon highlighted mount |
| Click segment | Click | Select and summon |
| ESC | Press | Cancel without summoning |
| Right-click | Press | Quick summon last mount |

## Selection Logic

```
1. On Z press: Show radial
2. Determine input direction:
   - Mouse: Angle from center to cursor
   - Gamepad: Stick angle
   - Keyboard: Arrow keys set direction
3. Highlight segment at that angle
4. On release: Summon highlighted mount
5. If no direction: Summon favorite/last used
```

## States

### Opening
- Fade in with scale animation
- Screen darkens slightly

### Selecting
- Hovered segment highlighted
- Center shows preview of hovered mount

### No Mounts
- Show "No mounts available"
- Link to mount collection

### Mount Unavailable
- Grayed out segment
- Tooltip: "Cannot use flying mount here"

### Summoning
- Selected segment pulses
- Cast bar appears (if cast time)

## Mount Type Indicators

| Type | Badge | Color |
|------|-------|-------|
| Ground | 🐎 | Brown |
| Flying | 🦅 | Sky Blue |
| Swimming | 🐠 | Ocean Blue |
| Combat | ⚔️ | Red |

## Styling Notes

- Radial background: Dark vignette
- Segments: Wedge-shaped, subtle borders
- Hover: Bright gold/yellow highlight
- Selected: Pulsing glow
- Icons: 48px, centered in segment
- Names: Below icons, truncate if long
- Center preview: 80px, animated
- Smooth 60fps segment transitions
- Gamepad-friendly large hit areas
