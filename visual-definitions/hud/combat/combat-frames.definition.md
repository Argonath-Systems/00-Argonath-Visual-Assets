# HUD: Combat Frames

> Health/mana frames for player, target, and party.

## Context
- **Domain**: 07-Combat
- **Spec Reference**: `07-Combat/SM-10-secondary-toolbar.md`
- **Type**: HUD Widget
- **Position**: Top-left (player), Top-center (target)

## Trigger
- Always visible (player frame)
- Target frame appears when targeting

## Dimensions
- **Player Frame**: 280px × 80px, Top-left
- **Target Frame**: 280px × 80px, Top-center
- **Party Frames**: 180px × 50px each, Left side

## ASCII Wireframe

```
PLAYER FRAME (Top-Left)
┌────────────────────────────────────────────────────┐
│  ┌────────┐  Frodo Baggins          Lvl 30        │
│  │        │  ████████████████░░░░░░ 2450/3000 HP  │
│  │[Avatar]│  ██████████░░░░░░░░░░░░ 180/350 MP    │
│  │        │  [🛡️][⚔️][💀] [Combat]               │
│  └────────┘                                        │
└────────────────────────────────────────────────────┘

TARGET FRAME (Top-Center, appears when targeting)
┌────────────────────────────────────────────────────┐
│            Mordor Orc              Lvl 32  [Skull] │
│            ████████████████░░░░░░ 75%              │
│            [🔥 Burning] [💔 Weakened]              │
│                                                    │
│  CAST BAR: Cleave       [██████████░░░░░] 1.2s    │
└────────────────────────────────────────────────────┘

PARTY FRAMES (Left Side, below player)
┌──────────────────────────────────┐
│ [A] Aragorn   ████████░░ 80%     │
│     Tank      ██████░░░░ 60%     │
├──────────────────────────────────┤
│ [A] Legolas   ██████████ 100%    │
│     DPS       ████████░░ 80%     │
├──────────────────────────────────┤
│ [A] Gandalf   ██░░░░░░░░ 20%  ⚠  │
│     Healer    █░░░░░░░░░ 10%     │
└──────────────────────────────────┘
```

## Structure

```
div.hud-combat-frames[data-hyui-layer="hud"]
│
├── div.player-frame.combat-frame
│   ├── img.player-portrait
│   ├── div.frame-info
│   │   ├── div.name-level
│   │   │   ├── p.character-name → "{{$player.name}}"
│   │   │   └── p.character-level → "Lvl {{$player.level}}"
│   │   ├── div.health-bar
│   │   │   ├── progress.hp-bar[value="{{$player.hpPercent}}"]
│   │   │   └── p.hp-text → "{{$player.hp}}/{{$player.maxHp}} HP"
│   │   ├── div.mana-bar
│   │   │   ├── progress.mp-bar[value="{{$player.mpPercent}}"]
│   │   │   └── p.mp-text → "{{$player.mp}}/{{$player.maxMp}} MP"
│   │   └── div.status-icons
│   │       └── {{#each player.buffs}}
│   │           widget-buff-icon
│   │       {{/each}}
│   └── div.combat-indicator (if in combat)
│       └── p → "[Combat]"
│
├── {{#if target}}
│   div.target-frame.combat-frame
│       ├── div.target-info
│       │   ├── div.name-level
│       │   │   ├── p.target-name → "{{$target.name}}"
│       │   │   ├── p.target-level → "Lvl {{$target.level}}"
│       │   │   └── span.difficulty-icon (skull if higher level)
│       │   ├── div.health-bar
│       │   │   └── progress.hp-bar → (percentage only for enemies)
│       │   └── div.debuff-icons
│       │       └── {{#each target.debuffs}}
│       │           widget-debuff-icon
│       │       {{/each}}
│       └── div.cast-bar (if casting)
│           ├── p.spell-name → "{{$target.castName}}"
│           ├── progress.cast-progress[value="{{$target.castProgress}}"]
│           └── p.cast-time → "{{$target.castRemaining}}"
│   {{/if}}
│
└── div.party-frames
    └── {{#each partyMembers}}
        div.party-member-frame.combat-frame-mini
            ├── img.member-portrait-mini
            ├── div.member-info
            │   ├── p.member-name → "{{$name}}"
            │   ├── p.member-role → "{{$role}}"
            │   ├── progress.member-hp
            │   └── progress.member-mp
            └── span.warning-icon (if low HP)
    {{/each}}
```

## Components Used

| Component | Count | Purpose |
|-----------|-------|---------|
| `widget-combat-frame` | 2 | Player, Target |
| `widget-party-frame` | 4 | Party members |
| `widget-buff-icon` | N | Buff display |
| `widget-debuff-icon` | N | Debuff display |
| `widget-cast-bar` | 1 | Enemy cast |
| `c-progress` | Many | HP/MP bars |

## Data Bindings

| Variable | Type | Source |
|----------|------|--------|
| `$player` | Object | PlayerService |
| `$player.hp/mp` | Number | Current values |
| `$player.buffs` | List | Active buffs |
| `$target` | Object | TargetService |
| `$target.debuffs` | List | Applied debuffs |
| `$target.casting` | Object | Cast info |
| `$partyMembers` | List | PartyService |

## Interactions

| Element | Event | Action |
|---------|-------|--------|
| Player frame | Click | Open character panel |
| Target frame | Click | (No action) |
| Party frame | Click | Target that member |
| Party frame | Right-click | Context menu |
| Buff icon | Hover | Show tooltip |
| Buff icon | Right-click | Cancel buff |

## States

### In Combat
- Red border glow
- Combat indicator visible

### Low Health
- HP bar turns red
- Warning icon (party)

### Dead
- Frame grayed out
- "Dead" text overlay

### Offline (Party)
- Grayed out
- "Offline" indicator

### Casting (Target)
- Cast bar visible
- Interruptible indicator

## Styling Notes

- Portrait: 64×64 (player), 48×48 (party)
- Health bar: Red, animated damage
- Mana bar: Blue
- Buff icons: 24×24, row limit 8
- Debuff icons: 24×24, red border
- Level skull: Red for 5+ levels higher
- Cast bar: Yellow/orange
- Party frames: Compact, stacked
- Combat glow: Pulsing red border
