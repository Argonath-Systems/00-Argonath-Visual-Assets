# Page: Guild Management

> Full guild interface: Roster, ranks, bank, logs, settings, emblem.

## Context
- **Domain**: 03-Social
- **Spec Reference**: `03-Social/04-guild-management-system.md`
- **Type**: Page
- **Layout**: `layout-tabbed-page`

## Trigger
- `G` key (default keybind)
- Social panel → Guild tab → "Open Guild"

## Dimensions
- **Container**: 750px width, 600px height

## ASCII Wireframe (Roster Tab)

```
┌────────────────────────────────────────────────────────────────────────────────┐
│░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│
│░░┌──────────────────────────────────────────────────────────────────────────┐░░│
│░░│  [Emblem]  FELLOWSHIP OF THE RING                            [Settings] │░░│
│░░│            "One does not simply walk into Mordor"                        │░░│
│░░├──────────────────────────────────────────────────────────────────────────┤░░│
│░░│  [Roster (25)]  [Ranks]  [Bank]  [Log]  [Tributes]                      │░░│
│░░├──────────────────────────────────────────────────────────────────────────┤░░│
│░░│                                                                          │░░│
│░░│  Search: [___________]  Filter: [All Ranks ▼]  Sort: [Online First ▼]   │░░│
│░░│                                                                          │░░│
│░░│  ┌─────────────────────────────────────────────────────────────────────┐ │░░│
│░░│  │ NAME            RANK        LEVEL   LAST ONLINE   NOTE       ACTION │ │░░│
│░░│  ├─────────────────────────────────────────────────────────────────────┤ │░░│
│░░│  │ ★ Gandalf       Guild Master  60    Online        Founder     [...]│ │░░│
│░░│  │   Aragorn       Officer       50    Online        War Lead    [...]│ │░░│
│░░│  │   Legolas       Veteran       48    Online                    [...]│ │░░│
│░░│  │   Gimli         Veteran       45    2 hours ago               [...]│ │░░│
│░░│  │   Frodo         Member        30    1 day ago     Ring-bearer [...]│ │░░│
│░░│  │   Sam           Member        28    1 day ago                 [...]│ │░░│
│░░│  │   Merry         Initiate      22    3 days ago                [...]│ │░░│
│░░│  │   Pippin        Initiate      20    5 days ago                [...]│ │░░│
│░░│  │   ...                                                               │ │░░│
│░░│  └─────────────────────────────────────────────────────────────────────┘ │░░│
│░░│                                                                          │░░│
│░░│  Members: 25/100    Online: 3    Weekly Active: 12                       │░░│
│░░│                                                                          │░░│
│░░│  [Invite Member]  [Message Online]                    [Leave Guild]      │░░│
│░░└──────────────────────────────────────────────────────────────────────────┘░░│
└────────────────────────────────────────────────────────────────────────────────┘
```

## ASCII Wireframe (Bank Tab)

```
┌──────────────────────────────────────────────────────────────────────────────┐
│  [Roster (25)]  [Ranks]  [Bank]  [Log]  [Tributes]                          │
├──────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│  GUILD TREASURY                                    Your Withdraw: 500g/day  │
│  ═════════════════════════════════════════════════════════════════════════  │
│                                                                              │
│  Gold: 15,234    Silver: 456    Copper: 78                    [Deposit]     │
│                                                                              │
│  BANK TABS                                                                  │
│  [Tab 1: General]  [Tab 2: Crafting]  [Tab 3: Consumables]  [Tab 4: Rare]  │
│                                                                              │
│  ┌───┬───┬───┬───┬───┬───┬───┬───┬───┬───┐                                 │
│  │[■]│[■]│[■]│[■]│[■]│[■]│[■]│[■]│[ ]│[ ]│                                 │
│  ├───┼───┼───┼───┼───┼───┼───┼───┼───┼───┤                                 │
│  │[■]│[■]│[ ]│[ ]│[ ]│[ ]│[ ]│[ ]│[ ]│[ ]│                                 │
│  ├───┼───┼───┼───┼───┼───┼───┼───┼───┼───┤                                 │
│  │[ ]│[ ]│[ ]│[ ]│[ ]│[ ]│[ ]│[ ]│[ ]│[ ]│                                 │
│  ├───┼───┼───┼───┼───┼───┼───┼───┼───┼───┤                                 │
│  │[ ]│[ ]│[ ]│[ ]│[ ]│[ ]│[ ]│[ ]│[ ]│[ ]│                                 │
│  └───┴───┴───┴───┴───┴───┴───┴───┴───┴───┘                                 │
│                                                                              │
│  Selected: Mithril Ore (x50)                                                │
│  [Withdraw: 1 ▼]  [Take]                                                    │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

## Structure

```
page-overlay
└── container.guild-management-page
    ├── container-title
    │   ├── img.guild-emblem
    │   ├── div.guild-header
    │   │   ├── p.guild-name → "{{$guildName}}"
    │   │   └── p.guild-motto → "{{$guildMotto}}"
    │   └── button#btn-settings → "Settings"
    │
    └── container-contents
        ├── nav.tabs#guild-tabs
        │   data-tabs="roster:Roster ({{$memberCount}}):roster-content,
        │              ranks:Ranks:ranks-content,
        │              bank:Bank:bank-content,
        │              log:Log:log-content,
        │              tributes:Tributes:tributes-content"
        │
        ├── div.tab-content#roster-content
        │   ├── div.roster-toolbar
        │   │   ├── input#member-search
        │   │   ├── select#filter-rank
        │   │   └── select#sort-by
        │   ├── div.roster-table
        │   │   ├── div.table-header
        │   │   └── div.table-body
        │   │       └── {{#each members}}
        │   │           └── widget-guild-member-row
        │   │       {{/each}}
        │   ├── div.roster-stats
        │   └── div.roster-actions
        │
        ├── div.tab-content#ranks-content
        │   └── (rank configuration interface)
        │
        ├── div.tab-content#bank-content
        │   ├── div.bank-header
        │   │   ├── widget-currency-display.guild-treasury
        │   │   └── button#btn-deposit → "Deposit"
        │   ├── div.bank-tabs
        │   ├── widget-item-grid.bank-grid
        │   └── div.bank-actions
        │
        ├── div.tab-content#log-content
        │   └── (activity log list)
        │
        └── div.tab-content#tributes-content
            └── (tribute steward management)
```

## Components Used

| Component | Count | Purpose |
|-----------|-------|---------|
| `c-tab-nav` | 1 | Tab switching |
| `widget-guild-member-row` | N | Member list entries |
| `widget-item-grid` | 1 | Bank items |
| `widget-currency-display` | 1 | Treasury |
| `c-button` | 10+ | Actions |
| `c-dropdown` | 4+ | Filters, selectors |
| `c-input` | 2 | Search fields |

## Data Bindings

| Variable | Type | Source |
|----------|------|--------|
| `$guildName` | String | GuildService |
| `$guildMotto` | String | GuildService |
| `$guildEmblem` | String | Emblem URL |
| `$members` | List | Roster data |
| `$memberCount` | Number | Total members |
| `$ranks` | List | Rank definitions |
| `$bankTabs` | List | Bank tab data |
| `$bankItems` | List | Current tab items |
| `$treasury` | Object | Gold/Silver/Copper |
| `$permissions` | Object | User permissions |

## Interactions

| Element | Event | Action |
|---------|-------|--------|
| Member row [...] | Click | Open member actions menu |
| Member row | Double-click | Whisper player |
| `#btn-invite` | Click | Open invite modal |
| Bank item | Click | Select item |
| Bank item | Double-click | Quick withdraw |
| `#btn-deposit` | Click | Open deposit modal |
| Rank row | Edit | Open rank editor |

## States

### Not in Guild
- Redirect to "Join or Create Guild" view

### Permission Limited
- Hide/disable actions user cannot perform

### Guild Master
- Full access to all tabs and actions

### Bank Full
- Deposit button disabled
- Warning message

## Styling Notes

- Guild emblem: 64px square in header
- Roster table: Striped rows, sticky header
- Online status: Colored indicator dot
- Rank colors: Configurable per rank
- Bank tabs: Horizontal button group
- Item slots: 48px with rarity borders
