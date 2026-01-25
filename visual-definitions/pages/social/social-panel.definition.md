# Page: Social Panel

> Combined social interface: Friends list, party management, LFG tool.

## Context
- **Domain**: 03-Social
- **Spec Reference**: `03-Social/11-group-friends-system.md`
- **Type**: Page
- **Layout**: `layout-tabbed-page`

## Trigger
- `O` key (default keybind)
- Main menu → Social

## Dimensions
- **Container**: 550px width, 500px height

## ASCII Wireframe (Friends Tab)

```
┌────────────────────────────────────────────────────────────────────────────────┐
│░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│
│░░┌──────────────────────────────────────────────────────────────────────────┐░░│
│░░│                              SOCIAL                                      │░░│
│░░├──────────────────────────────────────────────────────────────────────────┤░░│
│░░│  [Friends (12)]  [Party (3/5)]  [Guild]  [LFG]                          │░░│
│░░├──────────────────────────────────────────────────────────────────────────┤░░│
│░░│                                                                          │░░│
│░░│  Search: [_______________] [Add Friend]                                  │░░│
│░░│                                                                          │░░│
│░░│  ONLINE (4)                                                              │░░│
│░░│  ┌────────────────────────────────────────────────────────────────────┐  │░░│
│░░│  │ [●] [Avatar] Aragorn        Lvl 50 Human   Minas Tirith    [✉][⚔] │  │░░│
│░░│  ├────────────────────────────────────────────────────────────────────┤  │░░│
│░░│  │ [●] [Avatar] Legolas        Lvl 48 Elf     Rivendell       [✉][⚔] │  │░░│
│░░│  ├────────────────────────────────────────────────────────────────────┤  │░░│
│░░│  │ [●] [Avatar] Gimli          Lvl 45 Dwarf   Erebor          [✉][⚔] │  │░░│
│░░│  ├────────────────────────────────────────────────────────────────────┤  │░░│
│░░│  │ [◐] [Avatar] Gandalf        Lvl 60 ???     Away            [✉]    │  │░░│
│░░│  └────────────────────────────────────────────────────────────────────┘  │░░│
│░░│                                                                          │░░│
│░░│  OFFLINE (8)                                                             │░░│
│░░│  ┌────────────────────────────────────────────────────────────────────┐  │░░│
│░░│  │ [○] [Avatar] Frodo          Lvl 30 Hobbit  Last: 2 days    [✉]    │  │░░│
│░░│  ├────────────────────────────────────────────────────────────────────┤  │░░│
│░░│  │ [○] [Avatar] Sam            Lvl 28 Hobbit  Last: 3 days    [✉]    │  │░░│
│░░│  └────────────────────────────────────────────────────────────────────┘  │░░│
│░░│                                                                          │░░│
│░░└──────────────────────────────────────────────────────────────────────────┘░░│
└────────────────────────────────────────────────────────────────────────────────┘

● = Online    ◐ = Away/Busy    ○ = Offline
[✉] = Message    [⚔] = Invite to party
```

## ASCII Wireframe (Party Tab)

```
┌──────────────────────────────────────────────────────────────────────────────┐
│  [Friends (12)]  [Party (3/5)]  [Guild]  [LFG]                              │
├──────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│  CURRENT PARTY                                          [Leave Party]        │
│  ═══════════════════════════════════════════════════════════════════        │
│                                                                              │
│  ┌────────────────────────────────────────────────────────────────────────┐ │
│  │ ★ [Avatar] Aragorn (Leader)     Lvl 50 Human    Tank        [Promote]  │ │
│  │   ████████████████████░░░░   ████████████░░░░░░░                       │ │
│  ├────────────────────────────────────────────────────────────────────────┤ │
│  │   [Avatar] Legolas              Lvl 48 Elf      DPS         [Kick]     │ │
│  │   ██████████████████████░░   ████████░░░░░░░░░░                        │ │
│  ├────────────────────────────────────────────────────────────────────────┤ │
│  │   [Avatar] Gimli                Lvl 45 Dwarf    DPS         [Kick]     │ │
│  │   ████████████████░░░░░░░░   ██████████████████                        │ │
│  └────────────────────────────────────────────────────────────────────────┘ │
│                                                                              │
│  EMPTY SLOTS: 2                                                             │
│  ┌─────────────────────┐  ┌─────────────────────┐                          │
│  │    [Invite Friend]  │  │    [Invite Friend]  │                          │
│  └─────────────────────┘  └─────────────────────┘                          │
│                                                                              │
│  [Convert to Raid]                                  [Ready Check]           │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

## Structure

```
page-overlay
└── container.social-panel-page
    ├── container-title → "SOCIAL"
    └── container-contents
        ├── nav.tabs#social-tabs
        │   data-tabs="friends:Friends ({{$friendCount}}):friends-content,
        │              party:Party ({{$partySize}}/{{$partyMax}}):party-content,
        │              guild:Guild:guild-content,
        │              lfg:LFG:lfg-content"
        │
        ├── div.tab-content#friends-content[data-hyui-tab-id="friends"]
        │   ├── div.friends-toolbar
        │   │   ├── input#friend-search.c-input.search
        │   │   └── button#btn-add-friend → "Add Friend"
        │   ├── div.friends-section.online
        │   │   ├── p.section-header → "ONLINE ({{$onlineCount}})"
        │   │   └── div.friend-list
        │   │       └── {{#each onlineFriends}}
        │   │           └── widget-friend-entry
        │   │       {{/each}}
        │   └── div.friends-section.offline
        │       ├── p.section-header → "OFFLINE ({{$offlineCount}})"
        │       └── div.friend-list → ...
        │
        ├── div.tab-content#party-content[data-hyui-tab-id="party"]
        │   ├── div.party-header
        │   │   ├── p → "CURRENT PARTY"
        │   │   └── button#btn-leave-party → "Leave Party"
        │   ├── div.party-members
        │   │   └── {{#each partyMembers}}
        │   │       └── widget-party-member
        │   │   {{/each}}
        │   ├── div.party-empty-slots → ...
        │   └── div.party-actions
        │       ├── button#btn-convert-raid → "Convert to Raid"
        │       └── button#btn-ready-check → "Ready Check"
        │
        ├── div.tab-content#guild-content[data-hyui-tab-id="guild"]
        │   └── (guild summary / link to full guild page)
        │
        └── div.tab-content#lfg-content[data-hyui-tab-id="lfg"]
            └── (LFG browser widget)
```

## Components Used

| Component | Count | Purpose |
|-----------|-------|---------|
| `c-tab-nav` | 1 | Tab switching |
| `widget-friend-entry` | N | Friend list items |
| `widget-party-member` | 5 | Party member cards |
| `c-input` | 1 | Friend search |
| `c-button` | 8+ | Actions |
| `c-progress` | N×2 | Health/mana bars in party |

## Data Bindings

| Variable | Type | Source |
|----------|------|--------|
| `$friends` | List | FriendsService |
| `$onlineFriends` | List | Filtered |
| `$offlineFriends` | List | Filtered |
| `$friendCount` | Number | Total friends |
| `$partyMembers` | List | PartyService |
| `$partySize` | Number | Current members |
| `$partyMax` | Number | 5 (party) or 40 (raid) |
| `$isLeader` | Boolean | Permission check |

## Interactions

| Element | Event | Action |
|---------|-------|--------|
| Tab buttons | Click | Switch tab content |
| Friend entry [✉] | Click | Open whisper chat |
| Friend entry [⚔] | Click | Send party invite |
| Friend entry | Right-click | Context menu |
| `#btn-add-friend` | Click | Open add friend modal |
| Party [Kick] | Click | Confirm kick modal |
| `#btn-ready-check` | Click | Initiate ready check |

## States

### No Friends
- Empty state: "Add friends to see them here"

### No Party
- "You are not in a party"
- [Create Party] button

### Party Leader
- Can see Kick/Promote buttons
- Can Convert to Raid

### Party Member
- Cannot see leader actions
- Can Leave Party

## Styling Notes

- Status indicators: Colored dots (green/yellow/gray)
- Friend entries: Horizontal layout with avatar
- Party members: Larger cards with health/mana
- Leader: Star icon before name
- Offline friends: Muted colors
- Last online: Relative time format
