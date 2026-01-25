# Layout: Main Character Panel

> Unified tabbed container for all character-related pages with dropdown sub-menus.

## Context
- **Type**: Master Layout
- **Purpose**: Single window with tab navigation and dropdown sub-pages
- **Trigger**: `C` key, or ESC → Character

## Dimensions
- **Container**: 900px width, 700px height
- **Tab Bar**: 100% width, 48px height
- **Content Area**: 100% width, remaining height

## ASCII Wireframe

```
┌────────────────────────────────────────────────────────────────────────────────────────────┐
│░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│
│░░┌──────────────────────────────────────────────────────────────────────────────────────┐░░│
│░░│                              CHARACTER PANEL                                    [X]  │░░│
│░░├──────────────────────────────────────────────────────────────────────────────────────┤░░│
│░░│                                                                                      │░░│
│░░│  ┌─────────┐┌─────────┐┌─────────┐┌─────────┐┌─────────┐┌─────────┐┌─────────┐┌────┐ │░░│
│░░│  │📦      ▼││📜      ▼││👥      ▼││⚔️      ▼││🗺️      ▼││⚒️      ▼││🏰      ▼││🏆 ▼│ │░░│
│░░│  │Inventory││ Quest   ││ Social  ││ Faction ││  Map    ││  Work   ││ Dungeon ││More│ │░░│
│░░│  └─────────┘└─────────┘└─────────┘└─────────┘└─────────┘└─────────┘└─────────┘└────┘ │░░│
│░░│             ┌──────────┐                                                             │░░│
│░░│             │📖 Book   │ ← Dropdown menu (appears on click)                          │░░│
│░░│             │✏️ Editor │                                                             │░░│
│░░│             └──────────┘                                                             │░░│
│░░├──────────────────────────────────────────────────────────────────────────────────────┤░░│
│░░│                                                                                      │░░│
│░░│                         ┌────────────────────────────────┐                           │░░│
│░░│                         │                                │                           │░░│
│░░│                         │      TAB CONTENT AREA          │                           │░░│
│░░│                         │                                │                           │░░│
│░░│                         │   (Loads appropriate page      │                           │░░│
│░░│                         │    based on selected tab       │                           │░░│
│░░│                         │    and dropdown selection)     │                           │░░│
│░░│                         │                                │                           │░░│
│░░│                         └────────────────────────────────┘                           │░░│
│░░│                                                                                      │░░│
│░░└──────────────────────────────────────────────────────────────────────────────────────┘░░│
└────────────────────────────────────────────────────────────────────────────────────────────┘
```

## Tab Definitions with Dropdowns

| Tab | Icon | Keybind | Dropdown Items |
|-----|------|---------|----------------|
| **Inventory** | 📦 | `I` | Equipment, Bags, Currency, Cosmetics |
| **Quest** | 📜 | `J` | Quest Book, Quest Designer (Admin) |
| **Social** | 👥 | `O` | Friends & Party, Guild, Housing |
| **Faction** | ⚔️ | `U` | Reputation, War Overview |
| **Map** | 🗺️ | `M` | World Map, Zone Map, Discovered Locations |
| **Work** | ⚒️ | `K` | Professions, Recipes, Gathering Log |
| **Dungeon** | 🏰 | `Shift+I` | Group Finder, Dungeon Journal, Raid Planner |
| **More** | 🏆 | - | Achievements, Mounts, Pets, Titles, Collections, PvP |

## Dropdown Details

### 📦 Inventory Dropdown
| Item | Icon | Page |
|------|------|------|
| Equipment | 🗡️ | `inventory-equipment.hyuiml` |
| Bags | 🎒 | `inventory-bags.hyuiml` |
| Currency | 💰 | `inventory-currency.hyuiml` |
| Cosmetics | 👗 | `inventory-cosmetics.hyuiml` |

### 📜 Quest Dropdown
| Item | Icon | Page |
|------|------|------|
| Quest Book | 📖 | `quest-book.hyuiml` |
| Quest Designer | ✏️ | `quest-designer.hyuiml` (Admin only) |

### 👥 Social Dropdown
| Item | Icon | Page |
|------|------|------|
| Friends & Party | 👫 | `social-panel.hyuiml` |
| Guild | 🏛️ | `guild-management.hyuiml` |
| Housing | 🏠 | `housing-panel.hyuiml` |

### ⚔️ Faction Dropdown
| Item | Icon | Page |
|------|------|------|
| Reputation | ⭐ | `faction-panel.hyuiml` |
| War Overview | ⚔️ | `war-overview.hyuiml` |

### 🗺️ Map Dropdown
| Item | Icon | Page |
|------|------|------|
| World Map | 🌍 | `world-map.hyuiml` |
| Zone Map | 📍 | `zone-map.hyuiml` |
| Discovered | 🔍 | `discovered-locations.hyuiml` |

### ⚒️ Work Dropdown
| Item | Icon | Page |
|------|------|------|
| Professions | 📊 | `profession-panel.hyuiml` |
| Recipes | 📜 | `recipe-book.hyuiml` |
| Gathering Log | 🪵 | `gathering-log.hyuiml` |

### 🏰 Dungeon Dropdown
| Item | Icon | Page |
|------|------|------|
| Group Finder | 🔎 | `group-finder.hyuiml` |
| Dungeon Journal | 📕 | `dungeon-journal.hyuiml` |
| Raid Planner | 📋 | `raid-planner.hyuiml` |

### 🏆 More Dropdown
| Item | Icon | Page |
|------|------|------|
| Achievements | 🏆 | `achievements-panel.hyuiml` |
| Mounts | 🐎 | `mount-collection.hyuiml` |
| Pets | 🐕 | `pet-collection.hyuiml` |
| Titles | 👑 | `titles-panel.hyuiml` |
| Collections | 📚 | `collections-panel.hyuiml` |
| PvP | ⚔️ | `pvp-panel.hyuiml` |

## Structure

```
page-overlay
└── container.main-character-panel
    ├── container-title
    │   ├── p → "CHARACTER PANEL"
    │   └── button.close-btn → "×"
    │
    ├── nav.tabs.main-nav#character-tabs
    │   ├── div.tab-dropdown[data-tab="inventory"]
    │   │   ├── button.tab-btn
    │   │   │   ├── span.tab-icon → "📦"
    │   │   │   ├── span.tab-label → "Inventory"
    │   │   │   └── span.dropdown-arrow → "▼"
    │   │   └── div.dropdown-menu
    │   │       ├── button.dropdown-item[data-page="equipment"] → "🗡️ Equipment"
    │   │       ├── button.dropdown-item[data-page="bags"] → "🎒 Bags"
    │   │       ├── button.dropdown-item[data-page="currency"] → "💰 Currency"
    │   │       └── button.dropdown-item[data-page="cosmetics"] → "👗 Cosmetics"
    │   │
    │   ├── div.tab-dropdown[data-tab="quest"]
    │   │   ├── button.tab-btn
    │   │   │   ├── span.tab-icon → "📜"
    │   │   │   ├── span.tab-label → "Quest"
    │   │   │   └── span.dropdown-arrow → "▼"
    │   │   └── div.dropdown-menu
    │   │       ├── button.dropdown-item[data-page="quest-book"] → "📖 Quest Book"
    │   │       └── button.dropdown-item[data-page="quest-designer"][data-admin="true"] → "✏️ Quest Designer"
    │   │
    │   ├── div.tab-dropdown[data-tab="social"]
    │   │   ├── button.tab-btn
    │   │   │   ├── span.tab-icon → "👥"
    │   │   │   ├── span.tab-label → "Social"
    │   │   │   └── span.dropdown-arrow → "▼"
    │   │   └── div.dropdown-menu
    │   │       ├── button.dropdown-item[data-page="friends"] → "👫 Friends & Party"
    │   │       ├── button.dropdown-item[data-page="guild"] → "🏛️ Guild"
    │   │       └── button.dropdown-item[data-page="housing"] → "🏠 Housing"
    │   │
    │   ├── div.tab-dropdown[data-tab="faction"]
    │   │   ├── button.tab-btn
    │   │   │   ├── span.tab-icon → "⚔️"
    │   │   │   ├── span.tab-label → "Faction"
    │   │   │   └── span.dropdown-arrow → "▼"
    │   │   └── div.dropdown-menu
    │   │       ├── button.dropdown-item[data-page="reputation"] → "⭐ Reputation"
    │   │       └── button.dropdown-item[data-page="war-overview"] → "⚔️ War Overview"
    │   │
    │   ├── div.tab-dropdown[data-tab="map"]
    │   │   ├── button.tab-btn
    │   │   │   ├── span.tab-icon → "🗺️"
    │   │   │   ├── span.tab-label → "Map"
    │   │   │   └── span.dropdown-arrow → "▼"
    │   │   └── div.dropdown-menu
    │   │       ├── button.dropdown-item[data-page="world-map"] → "🌍 World Map"
    │   │       ├── button.dropdown-item[data-page="zone-map"] → "📍 Zone Map"
    │   │       └── button.dropdown-item[data-page="discovered"] → "🔍 Discovered"
    │   │
    │   ├── div.tab-dropdown[data-tab="work"]
    │   │   ├── button.tab-btn
    │   │   │   ├── span.tab-icon → "⚒️"
    │   │   │   ├── span.tab-label → "Work"
    │   │   │   └── span.dropdown-arrow → "▼"
    │   │   └── div.dropdown-menu
    │   │       ├── button.dropdown-item[data-page="professions"] → "📊 Professions"
    │   │       ├── button.dropdown-item[data-page="recipes"] → "📜 Recipes"
    │   │       └── button.dropdown-item[data-page="gathering"] → "🪵 Gathering Log"
    │   │
    │   ├── div.tab-dropdown[data-tab="dungeon"]
    │   │   ├── button.tab-btn
    │   │   │   ├── span.tab-icon → "🏰"
    │   │   │   ├── span.tab-label → "Dungeon"
    │   │   │   └── span.dropdown-arrow → "▼"
    │   │   └── div.dropdown-menu
    │   │       ├── button.dropdown-item[data-page="group-finder"] → "🔎 Group Finder"
    │   │       ├── button.dropdown-item[data-page="dungeon-journal"] → "📕 Dungeon Journal"
    │   │       └── button.dropdown-item[data-page="raid-planner"] → "📋 Raid Planner"
    │   │
    │   └── div.tab-dropdown[data-tab="more"]
    │       ├── button.tab-btn
    │       │   ├── span.tab-icon → "🏆"
    │       │   ├── span.tab-label → "More"
    │       │   └── span.dropdown-arrow → "▼"
    │       └── div.dropdown-menu
    │           ├── button.dropdown-item[data-page="achievements"] → "🏆 Achievements"
    │           ├── button.dropdown-item[data-page="mounts"] → "🐎 Mounts"
    │           ├── button.dropdown-item[data-page="pets"] → "🐕 Pets"
    │           ├── button.dropdown-item[data-page="titles"] → "👑 Titles"
    │           ├── button.dropdown-item[data-page="collections"] → "📚 Collections"
    │           └── button.dropdown-item[data-page="pvp"] → "⚔️ PvP"
    │
    └── div.tab-content-area
        └── div.tab-content#dynamic-content
            └── (Loads selected page dynamically based on dropdown selection)
```

## Keybind Behavior

- `C` → Opens panel to last-used tab/page
- `I` → Opens directly to Inventory > Equipment
- `J` → Opens directly to Quest > Quest Book
- `O` → Opens directly to Social > Friends & Party
- `U` → Opens directly to Faction > Reputation
- `M` → Opens directly to Map > World Map
- `K` → Opens directly to Work > Professions
- `Shift+I` → Opens directly to Dungeon > Group Finder

## Dropdown Interactions

| Element | Event | Action |
|---------|-------|--------|
| Tab button | Click | Open dropdown menu |
| Tab button | Hover (optional) | Preview dropdown |
| Dropdown item | Click | Load that page, close dropdown |
| Outside click | Click | Close dropdown |
| ESC | Press | Close dropdown / close panel |

## States

### Tab with Dropdown Open
- Tab highlighted
- Dropdown visible below tab
- Arrow rotated (▲)

### Dropdown Item Selected
- Item highlighted
- Current selection shown with checkmark

### Admin-Only Items
- Quest Designer: Only visible to admins
- Raid Planner: Only visible to raid leaders

### Notification Badges
- Tabs can show notification badges
- e.g., New achievement, guild invite pending

## Styling Notes

- Dropdown arrow: Small, rotates on open
- Dropdown menu: Appears below tab
- Menu items: Icon + text, hover highlight
- Selected item: Checkmark or highlight
- Shadows: Subtle drop shadow on dropdown
- Animation: Slide down / fade in
- Tabs: Horizontal, icon + text + arrow
- Active tab: Gold/bright border, lifted appearance
- Inactive tabs: Darker, subtle
- Tab icons: 24px
- Content area: Full remaining space
- Consistent dark theme across all tabs
