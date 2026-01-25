# HUD: Mount HUD

> Mount controls and stamina display while mounted.

## Context
- **Domain**: 08-World
- **Spec Reference**: `08-World/09-mount-system.md`
- **Type**: HUD Widget (Contextual)
- **Position**: Bottom-center (replaces/augments action bar)

## Trigger
- Appears when player mounts
- Disappears when dismounted

## Dimensions
- **Container**: 350px width, 100px height
- **Position**: Centered, above action bar

## ASCII Wireframe

```
                    ┌──────────────────────────────────────────────────┐
                    │              🐎 SHADOWFAX                        │
                    │                                                  │
                    │  STAMINA  [████████████████░░░░░░░░] 75%         │
                    │                                                  │
                    │  ┌────────┐  ┌────────┐  ┌────────┐              │
                    │  │ Sprint │  │ Jump   │  │Dismount│              │
                    │  │  [1]   │  │ [Space]│  │  [X]   │              │
                    │  └────────┘  └────────┘  └────────┘              │
                    │                                                  │
                    │  Speed: +45%                        Lvl 40       │
                    └──────────────────────────────────────────────────┘
```

## ASCII Wireframe (Flying Mount)

```
                    ┌──────────────────────────────────────────────────┐
                    │              🦅 GWAIHIR                          │
                    │                                                  │
                    │  STAMINA  [████████████░░░░░░░░░░░░] 55%         │
                    │  ALTITUDE [████████████████████░░░░] 80%         │
                    │                                                  │
                    │  ┌────────┐  ┌────────┐  ┌────────┐  ┌────────┐  │
                    │  │ Sprint │  │ Ascend │  │Descend │  │Dismount│  │
                    │  │  [1]   │  │ [Space]│  │ [Ctrl] │  │  [X]   │  │
                    │  └────────┘  └────────┘  └────────┘  └────────┘  │
                    │                                                  │
                    │  Speed: +60%  Flight Ceiling: 500m    Lvl 35    │
                    └──────────────────────────────────────────────────┘
```

## Structure

```
div.hud-mount-hud[data-hyui-layer="hud"]
├── div.mount-header
│   ├── span.mount-icon → "🐎" (or mount type icon)
│   └── p.mount-name → "{{$mount.name}}"
│
├── div.mount-bars
│   ├── div.stamina-bar
│   │   ├── label → "STAMINA"
│   │   └── progress.stamina-progress[value="{{$staminaPercent}}"]
│   └── {{#if mount.canFly}}
│       div.altitude-bar
│           ├── label → "ALTITUDE"
│           └── progress.altitude-progress[value="{{$altitudePercent}}"]
│   {{/if}}
│
├── div.mount-abilities
│   ├── div.ability-slot
│   │   ├── button#ability-sprint → "Sprint"
│   │   └── p.keybind → "[1]"
│   ├── div.ability-slot
│   │   ├── button#ability-jump → "Jump" / "Ascend"
│   │   └── p.keybind → "[Space]"
│   ├── {{#if mount.canFly}}
│       div.ability-slot
│           ├── button#ability-descend → "Descend"
│           └── p.keybind → "[Ctrl]"
│   {{/if}}
│   └── div.ability-slot
│       ├── button#ability-dismount → "Dismount"
│       └── p.keybind → "[X]"
│
└── div.mount-stats
    ├── p.speed-bonus → "Speed: +{{$mount.speedBonus}}%"
    ├── {{#if mount.canFly}}
        p.flight-ceiling → "Flight Ceiling: {{$mount.maxAltitude}}m"
    {{/if}}
    └── p.mount-level → "Lvl {{$mount.level}}"
```

## Components Used

| Component | Count | Purpose |
|-----------|-------|---------|
| `c-progress` | 2 | Stamina, Altitude |
| `widget-ability-button` | 4 | Mount abilities |

## Data Bindings

| Variable | Type | Source |
|----------|------|--------|
| `$mount` | Object | MountService.current |
| `$mount.name` | String | Mount name |
| `$mount.stamina` | Number | Current stamina |
| `$mount.maxStamina` | Number | Max stamina |
| `$staminaPercent` | Number | Computed % |
| `$mount.canFly` | Boolean | Flying mount |
| `$altitudePercent` | Number | Height % |
| `$mount.speedBonus` | Number | Speed boost |

## Interactions

| Element | Event | Action |
|---------|-------|--------|
| Sprint | Click/[1] | Boost speed (uses stamina) |
| Jump/Ascend | Click/[Space] | Jump or fly up |
| Descend | Click/[Ctrl] | Fly down |
| Dismount | Click/[X] | Dismount |

## States

### Ground Mount
- No altitude bar
- Jump ability

### Flying Mount
- Altitude bar visible
- Ascend/Descend abilities

### Stamina Depleted
- Sprint disabled
- "Recovering" indicator

### Combat Mount
- Additional attack abilities
- Combat mode indicator

### Swimming
- Swim speed shown
- Different abilities

## Styling Notes

- Background: Dark, matches action bar
- Mount icon: 32px, type-specific
- Stamina bar: Yellow/gold gradient
- Altitude bar: Light blue gradient
- Ability buttons: 48px squares
- Keybind labels: Small, below buttons
- Speed bonus: Green text
- Level: Right-aligned
- Compact layout for minimal obstruction
