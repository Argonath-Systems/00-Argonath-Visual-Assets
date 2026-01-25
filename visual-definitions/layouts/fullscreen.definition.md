# Layout: Fullscreen Container

> Centered container that fills most of the viewport with a dimmed background overlay.

## Context
- **Type**: Layout Template
- **Usage**: Character creation, Settings, World map, full-focus pages

## Dimensions
- **Overlay**: Full screen (100% × 100%)
- **Container**: 80% width, 90% height, centered

## ASCII Wireframe

```
┌──────────────────────────────────────────────────────────────────────────────┐
│░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│
│░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│
│░░░░┌────────────────────────────────────────────────────────────────────┐░░░░│
│░░░░│                         CONTAINER TITLE                            │░░░░│
│░░░░├────────────────────────────────────────────────────────────────────┤░░░░│
│░░░░│                                                                    │░░░░│
│░░░░│                                                                    │░░░░│
│░░░░│                                                                    │░░░░│
│░░░░│                        {{$content}}                                │░░░░│
│░░░░│                                                                    │░░░░│
│░░░░│                                                                    │░░░░│
│░░░░│                                                                    │░░░░│
│░░░░│                                                                    │░░░░│
│░░░░└────────────────────────────────────────────────────────────────────┘░░░░│
│░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│
│░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│
└──────────────────────────────────────────────────────────────────────────────┘
░ = Dimmed overlay (bg-screen-overlay at 70% opacity)
```

## Structure

```
page-overlay
└── container.layout-fullscreen
    ├── container-title
    │   └── {{$titleContent}}  (optional extra title widgets)
    └── container-contents
        └── {{$content}}
```

## Slots

| Slot | Required | Description |
|------|----------|-------------|
| `$pageTitle` | Yes | Container header title text |
| `$titleContent` | No | Additional widgets in title bar (e.g., close button) |
| `$content` | Yes | Main page content |

## CSS Classes

| Class | Purpose |
|-------|---------|
| `.page-overlay` | Full-screen dimmed background |
| `.container` | Hytale window frame |
| `.layout-fullscreen` | Centers and sizes container |
| `.container-title` | Title bar area |
| `.container-contents` | Main content area |

## Styling Notes

- Container uses `anchor-width: 80%` relative to parent
- Container uses `anchor-height: 90%` relative to parent
- Horizontal and vertical centering via anchor offsets
- Overlay background: `#000000(0.7)`
- Container background: `--bg-panel` (#2a2a3e)

## Template Variables

```
{{$pageTitle}}      - String: Window title
{{$titleContent}}   - HTML: Optional title bar widgets
{{$content}}        - HTML: Main content markup
```
