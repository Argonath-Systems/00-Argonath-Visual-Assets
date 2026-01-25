# Layout: Sidebar

> Main content area with a fixed-width sidebar on the right. Ideal for list + detail views.

## Context
- **Type**: Layout Template
- **Usage**: Inventory, Quest book, Crafting, any list-detail pattern

## Dimensions
- **Overlay**: Full screen
- **Container**: 800px width, 600px height, centered
- **Main Area**: 70% width (flex-weight: 7)
- **Sidebar**: 30% width (flex-weight: 3)

## ASCII Wireframe

```
┌──────────────────────────────────────────────────────────────────────────────┐
│░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│
│░░░░┌────────────────────────────────────────────────────────────────────┐░░░░│
│░░░░│                         PAGE TITLE                                 │░░░░│
│░░░░├──────────────────────────────────────────┬─────────────────────────┤░░░░│
│░░░░│                                          │                         │░░░░│
│░░░░│                                          │                         │░░░░│
│░░░░│                                          │                         │░░░░│
│░░░░│           {{$mainContent}}               │   {{$sidebarContent}}   │░░░░│
│░░░░│                                          │                         │░░░░│
│░░░░│              (70%)                       │        (30%)            │░░░░│
│░░░░│                                          │                         │░░░░│
│░░░░│                                          │                         │░░░░│
│░░░░│                                          │                         │░░░░│
│░░░░└──────────────────────────────────────────┴─────────────────────────┘░░░░│
│░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│
└──────────────────────────────────────────────────────────────────────────────┘
```

## Structure

```
page-overlay
└── container.layout-sidebar
    ├── container-title
    │   └── {{$titleContent}}
    └── container-contents
        ├── div.layout-main (flex-weight: 7)
        │   └── {{$mainContent}}
        ├── div.layout-divider
        └── div.layout-sidebar (flex-weight: 3)
            └── {{$sidebarContent}}
```

## Slots

| Slot | Required | Description |
|------|----------|-------------|
| `$pageTitle` | Yes | Container header title |
| `$titleContent` | No | Title bar widgets |
| `$mainContent` | Yes | Primary content (left/larger area) |
| `$sidebarContent` | Yes | Secondary content (right/smaller area) |

## CSS Classes

| Class | Purpose |
|-------|---------|
| `.layout-sidebar` | Enables horizontal split layout |
| `.layout-main` | Main content panel (flex-weight: 7) |
| `.layout-divider` | Visual separator between panels |
| `.layout-sidebar-panel` | Sidebar panel (flex-weight: 3) |

## Styling Notes

- Parent uses `layout-mode: Left` for horizontal arrangement
- Divider is 2px wide with `--border-default` color
- Gap between panels: `--spacing-md` (16px)
- Both panels have internal padding: `--spacing-md`
- Sidebar has slightly darker background: `--bg-panel-dark`

## Common Patterns

### List + Detail (Inventory)
```
mainContent:     Scrollable item list
sidebarContent:  Selected item details, stats, actions
```

### Browse + Preview (Quest Book)
```
mainContent:     Quest categories and entries
sidebarContent:  Selected quest description, rewards
```

### Recipe + Materials (Crafting)
```
mainContent:     Recipe browser with filters
sidebarContent:  Selected recipe, required materials, craft button
```
