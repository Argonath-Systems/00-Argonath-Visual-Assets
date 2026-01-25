# Layout: Tabbed Page

> Container with horizontal tab navigation at the top and swappable content area below.

## Context
- **Type**: Layout Template
- **Usage**: Social panel, Guild management, Settings, Faction panel

## Dimensions
- **Overlay**: Full screen
- **Container**: 600px width, 500px height, centered
- **Tab Bar**: Full width, 40px height
- **Content Area**: Remaining height

## ASCII Wireframe

```
┌──────────────────────────────────────────────────────────────────────────────┐
│░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│
│░░░░┌────────────────────────────────────────────────────────────────────┐░░░░│
│░░░░│                         PAGE TITLE                                 │░░░░│
│░░░░├────────────────────────────────────────────────────────────────────┤░░░░│
│░░░░│  ┌──────┐ ┌──────┐ ┌──────┐ ┌──────┐                               │░░░░│
│░░░░│  │ Tab1 │ │ Tab2 │ │ Tab3 │ │ Tab4 │          (tab navigation)    │░░░░│
│░░░░│  └──────┘ └──────┘ └──────┘ └──────┘                               │░░░░│
│░░░░├────────────────────────────────────────────────────────────────────┤░░░░│
│░░░░│                                                                    │░░░░│
│░░░░│                                                                    │░░░░│
│░░░░│                    {{$tabContent}}                                 │░░░░│
│░░░░│                                                                    │░░░░│
│░░░░│              (content changes based on selected tab)               │░░░░│
│░░░░│                                                                    │░░░░│
│░░░░│                                                                    │░░░░│
│░░░░└────────────────────────────────────────────────────────────────────┘░░░░│
│░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│
└──────────────────────────────────────────────────────────────────────────────┘
```

## Structure

```
page-overlay
└── container.layout-tabbed-page
    ├── container-title
    └── container-contents
        ├── nav.tabs#{{$tabNavId}}
        │   data-tabs="tab1:Label1:content1,tab2:Label2:content2,..."
        │   data-selected="tab1"
        │
        ├── div.tab-content#content1[data-hyui-tab-id="tab1"]
        │   └── {{$tab1Content}}
        │
        ├── div.tab-content#content2[data-hyui-tab-id="tab2"]
        │   └── {{$tab2Content}}
        │
        └── ... (additional tab contents)
```

## Slots

| Slot | Required | Description |
|------|----------|-------------|
| `$pageTitle` | Yes | Container header title |
| `$tabNavId` | Yes | Unique ID for tab navigation |
| `$tabs` | Yes | Tab definitions (see format below) |
| `$selectedTab` | No | Initially selected tab ID (defaults to first) |
| `$tab{N}Content` | Yes | Content for each tab |

## Tab Definition Format

```
data-tabs="tabId:Label:contentId,tabId2:Label2:contentId2"

Example:
data-tabs="friends:Friends:friends-content,party:Party:party-content,guild:Guild:guild-content"
```

## CSS Classes

| Class | Purpose |
|-------|---------|
| `.layout-tabbed-page` | Container modifier |
| `.tabs` | Tab navigation bar |
| `.tab-content` | Tab content panel (hidden by default) |
| `.tab-content.active` | Currently visible tab content |

## Styling Notes

- Tab bar uses `layout-mode: Left` with `gap: 4`
- Active tab has `--bg-active` background and `--text-accent` color
- Inactive tabs have `--bg-panel` background
- Tab hover: `--bg-hover` background
- Content area has padding: `--spacing-md`
- Smooth content swap (no animation in HyUI, instant swap)

## Tab Button States

| State | Background | Text Color | Border |
|-------|------------|------------|--------|
| Default | `--bg-panel` | `--text-secondary` | None |
| Hover | `--bg-hover` | `--text-primary` | None |
| Active | `--bg-active` | `--text-accent` | Bottom: `--border-accent` |
| Disabled | `--bg-disabled` | `--text-muted` | None |

## Common Patterns

### Social Panel Tabs
```
tabs: friends, party, guild, lfg
```

### Settings Tabs
```
tabs: gameplay, audio, video, controls, accessibility
```

### Faction Panel Tabs
```
tabs: gondor, rohan, mordor, rivendell (one per major faction)
```

### Guild Management Tabs
```
tabs: roster, ranks, bank, log, settings
```
