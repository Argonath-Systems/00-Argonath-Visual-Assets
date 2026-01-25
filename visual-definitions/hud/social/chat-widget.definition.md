# HUD: Chat Widget

> In-game chat interface with channels and whispers.

## Context
- **Domain**: 03-Social
- **Spec Reference**: `03-Social/11-group-friends-system.md`
- **Type**: HUD Widget
- **Position**: Bottom-left corner

## Trigger
- Always visible (can be minimized)
- Enter key opens input

## Dimensions
- **Container**: 400px width, 250px height
- **Position**: Left: 20px, Bottom: 100px

## ASCII Wireframe

```
┌────────────────────────────────────────────────────────────────┐
│ [General] [Party] [Guild] [Trade] [Whisper]              [−][⚙]│
├────────────────────────────────────────────────────────────────┤
│                                                                │
│ [General] Aragorn: Looking for group for Moria!                │
│ [General] Legolas: I'll join, DPS here                         │
│ [Party] Gimli: Ready when you are                              │
│ [System] You have joined the party.                            │
│ [Guild] Gandalf: Guild meeting at 8pm!                         │
│ [Whisper] From Frodo: Can you help me with a quest?            │
│ [Combat] You hit Orc for 245 damage.                           │
│ [Combat] Orc hits you for 78 damage.                           │
│ [Loot] You received: Mithril Ore x3                            │
│                                                                │
│                                                                │
├────────────────────────────────────────────────────────────────┤
│ [General ▼] Type message...                            [Send]  │
└────────────────────────────────────────────────────────────────┘
```

## ASCII Wireframe (Minimized)

```
┌────────────────────────────────────────┐
│ [Guild] Gandalf: Guild meeting at 8pm! │  ← Most recent message
│                           [+] (expand) │
└────────────────────────────────────────┘
```

## Structure

```
div.hud-chat-widget[data-hyui-layer="hud"]
├── div.chat-tabs
│   ├── button.chat-tab[data-channel="general"] → "General"
│   ├── button.chat-tab[data-channel="party"] → "Party"
│   ├── button.chat-tab[data-channel="guild"] → "Guild"
│   ├── button.chat-tab[data-channel="trade"] → "Trade"
│   ├── button.chat-tab.whisper[data-channel="whisper"] → "Whisper"
│   └── div.chat-controls
│       ├── button.btn-minimize → "−"
│       └── button.btn-settings → "⚙"
│
├── div.chat-messages
│   └── {{#each messages}}
│       div.chat-message[data-channel="{{$channel}}"]
│           ├── span.channel-tag → "[{{$channel}}]"
│           ├── span.sender (if applicable) → "{{$sender}}:"
│           └── span.message-text → "{{$text}}"
│   {{/each}}
│
└── div.chat-input
    ├── select.channel-selector
    │   └── option → General, Party, Guild, etc.
    ├── input.message-input[placeholder="Type message..."]
    └── button.btn-send → "Send"
```

## Channel Colors

| Channel | Color | Example |
|---------|-------|---------|
| General | White | `#ffffff` |
| Party | Blue | `#5c9eff` |
| Guild | Green | `#40c040` |
| Trade | Orange | `#ff9040` |
| Whisper | Pink | `#ff80ff` |
| System | Yellow | `#ffff00` |
| Combat | Red | `#ff6060` |
| Loot | Purple | `#a060ff` |

## Components Used

| Component | Count | Purpose |
|-----------|-------|---------|
| `c-tab-button` | 5+ | Channel tabs |
| `c-input` | 1 | Message input |
| `c-dropdown` | 1 | Channel selector |
| `c-button` | 3 | Send, minimize, settings |

## Data Bindings

| Variable | Type | Source |
|----------|------|--------|
| `$messages` | List | ChatService |
| `$activeChannel` | String | Current filter |
| `$unreadCounts` | Object | Per-channel counts |
| `$replyTarget` | String | Whisper target |

## Interactions

| Element | Event | Action |
|---------|-------|--------|
| Tab | Click | Filter to channel |
| Message sender | Click | Start whisper |
| Enter key | Press | Send message |
| Up arrow | Press | Previous message |
| `/command` | Input | Chat commands |
| Link in chat | Click | Open link |
| Item link | Click | Show tooltip |

## Chat Commands

| Command | Action |
|---------|--------|
| `/p [msg]` | Party chat |
| `/g [msg]` | Guild chat |
| `/w [name] [msg]` | Whisper |
| `/r [msg]` | Reply to last whisper |
| `/yell [msg]` | Zone-wide (limited) |
| `/emote [text]` | Custom emote |

## States

### Expanded (Default)
- Full chat window
- All tabs visible

### Minimized
- Single line with last message
- Expand button

### Whisper Active
- Pink highlight on tab
- Reply shortcut active

### Unread Messages
- Badge on tab with count

### Scrolled Up
- "New messages" indicator
- Click to scroll down

## Styling Notes

- Background: Dark semi-transparent
- Message area: Scrollable
- Channel tags: Colored, bracketed
- Sender names: Clickable, bold
- Timestamps: Optional, subtle
- Input field: Dark with border
- Tabs: Compact, with unread badges
- Links: Underlined, colored
- Item links: Rarity-colored brackets
