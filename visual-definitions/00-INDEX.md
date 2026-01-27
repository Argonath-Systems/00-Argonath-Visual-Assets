# Visual UI/HUD Component Index

> [!abstract] Overview
> This directory contains comprehensive visual definitions for all UI/HUD elements across the Argonath Systems server. Each definition specifies components, widgets, pages, dependencies, and theming requirements for HTML+CSS implementation (via HyUI).

## � Directory Structure

```
visual/
├── 00-INDEX.md (this file)
├── 01-hytale-base-theme.md ✅
├── 02-lotr-theme.md ✅
├── SUMMARY.md ✅
├── components/
│   └── 00-component-library.md ✅
├── pages/
│   ├── main-menu-pane.md ✅ (NEW)
│   ├── character-selection.md ✅
│   ├── character-creation.md ✅
│   ├── marketplace.md ✅
│   ├── quest-designer.md ✅
│   ├── faction-panel.md ✅
│   ├── mount-system.md ✅
│   ├── guild-management.md ✅ (Phase 2)
│   ├── social-panel.md ✅ (Phase 2)
│   ├── inventory-equipment.md ✅ (Phase 2)
│   ├── skill-tree.md ✅ (Phase 2)
│   └── crafting.md ✅ (Phase 2)
├── hud/
│   ├── main-hud-container.md ✅ (NEW)
│   ├── quest-tracker.md ✅
│   ├── npc-dialogue.md ✅
│   ├── combat-frames.md ✅
│   ├── action-bar.md ✅
│   ├── minimap.md ✅
│   └── chat-widget.md ✅ (Phase 2)
└── widgets/
    └── 00-widget-catalog.md ✅
```

## 📚 Core Documentation

### Foundation
- **[01-hytale-base-theme.md](01-hytale-base-theme.md)** - Default Hytale visual style (colors, typography, spacing)
### Completed Definitions

#### Foundation
- **[01-hytale-base-theme.md](01-hytale-base-theme.md)** - Hytale default theme (blue/gold, modern MMO)
- **[02-lotr-theme.md](02-lotr-theme.md)** - Lord of the Rings themed overrides (parchment, elvish fonts)
- **[components/00-component-library.md](components/00-component-library.md)** - Atomic UI components built from HyUI primitives

#### Pages (Full-Screen Interfaces)
- **[pages/main-menu-pane.md](pages/main-menu-pane.md)** - ESC menu with unified navigation (NEW)
- **[pages/character-selection.md](pages/character-selection.md)** - Multi-character selection screen
- **[pages/character-creation.md](pages/character-creation.md)** - Race/class selection, appearance customization, attribute allocation
- **[pages/marketplace.md](pages/marketplace.md)** - Auction house, browsing, bidding
- **[pages/quest-designer.md](pages/quest-designer.md)** - Visual node-based quest editor (admin tool)
- **[pages/faction-panel.md](pages/faction-panel.md)** - Faction reputation, rewards, quests
- **[pages/mount-system.md](pages/mount-system.md)** - Mount collection, taming, mounted HUD
- **[pages/guild-management.md](pages/guild-management.md)** - Guild roster, ranks, bank, emblem (Phase 2)
- **[pages/social-panel.md](pages/social-panel.md)** - Friends, party finder, LFG (Phase 2)
- **[pages/inventory-equipment.md](pages/inventory-equipment.md)** - Equipment, bags, currency (Phase 2)
- **[pages/skill-tree.md](pages/skill-tree.md)** - PoE-style passive skill tree (Phase 2)
- **[pages/crafting.md](pages/crafting.md)** - Profession management, recipes (Phase 2)

#### HUD (Overlay Elements)
- **[hud/main-hud-container.md](hud/main-hud-container.md)** - Main HUD overlay, nameplates, target frame, keybinds (NEW)
- **[hud/quest-tracker.md](hud/quest-tracker.md)** - Active quest objectives HUD overlay
- **[hud/npc-dialogue.md](hud/npc-dialogue.md)** - NPC conversation modal with branching choices
- **[hud/combat-frames.md](hud/combat-frames.md)** - Player/target/party/boss unit frames with buffs/debuffs
- **[hud/minimap.md](hud/minimap.md)** - Local navigation with POI markers and zone info
- **[hud/action-bar.md](hud/action-bar.md)** - Primary/secondary action bars with abilities and cooldowns
- **[hud/chat-widget.md](hud/chat-widget.md)** - Multi-channel chat system (Phase 2)

#### Widgets (Reusable Components)
- **[widgets/00-widget-catalog.md](widgets/00-widget-catalog.md)** - Complete widget library documentation (70+ widgets)

### Planned Definitions

#### Pages (Domain-Specific)
- **Quest Book** - Quest journal, categories, history (Domain 05)
- **Quest Designer** - Visual quest editor with node graph (Domain 05)
- **Skill Tree** - PoE-style massive passive tree (Domain 09)
- **Guild Management** - Guild roster, banking, permissions (Domain 01)
- **Social Panel** - Friends list, party finder, chat (Domain 03)
- **Inventory** - Bags, equipment, accessories (Domain 09)
- **Crafting** - Workbench, recipes, materials (Domain 04)
- **Map** - World map, waypoints, fog of war (Domain 08)

#### HUD (Overlays)
- **Combat Frames** - Health, mana, buffs, target frames (Domain 07)
- **Resource Bars** - Player health/mana/stamina bars (Domain 07)
- **Minimap** - Compass, coordinates, nearby entities (Domain 08)
- **Secondary Toolbar** - Skill/inventory extension bar (Domain 07)
- **Mount UI** - Taming progress, mount status (Domain 08)

#### Widgets (Reusable Functional Groups)
- **Inventory Grid** - Item slots, drag-drop, tooltips
- **Currency Display** - Multi-currency balance widget
- **Chat Panel** - Tabbed chat with channels
- **Party Frames** - Party member health/mana
- **Guild Roster** - Scrollable member list
- **Loot Table** - Drop visualization for dungeons

## 🎨 Design Principles

### HyUI Capabilities & Constraints

**Supported HTML Tags:**
```html
<div>                       <!-- GroupBuilder: containers, layout -->
<p>, <label>                <!-- LabelBuilder: text display -->
<button>                    <!-- ButtonBuilder: interactive buttons -->
<input type="text">         <!-- TextFieldBuilder -->
<input type="number">       <!-- NumberFieldBuilder -->
<input type="range">        <!-- SliderBuilder -->
<input type="checkbox">     <!-- CheckBoxBuilder -->
<input type="color">        <!-- ColorPickerBuilder -->
<input type="reset">        <!-- CancelTextButton -->
<progress>                  <!-- ProgressBarBuilder -->
<span class="item-icon">    <!-- ItemIconBuilder: in-game items -->
<img>                       <!-- ImageBuilder: static images -->
```

**Supported CSS Properties:**
```css
/* Text Styling */
color, font-size, font-weight, text-transform, text-align

/* Layout */
layout-mode, layout         /* Top, Left, Center, Full, etc. */
vertical-align, horizontal-align, align
flex-weight

/* Positioning (Anchor-based, NOT absolute) */
anchor-left, anchor-top, anchor-right, anchor-bottom
anchor-width, anchor-height

/* Visuals */
background-image            /* url('asset@2x.png') - relative to Common/UI/Custom */
background-color            /* #RRGGBB or #RRGGBB(opacity) */
visibility, display         /* hidden/shown, none/block */
border                      /* Standard border support */

/* Special Classes */
.page-overlay               /* Full-screen dimmed background */
.container                  /* Hytale window frame with title */
.container-title            /* Title area children */
.container-contents         /* Main content area */
.back-button                /* Standard back button */
```

**NOT Supported (HyUI Limitations):**
```css
❌ transform, clip-path, box-shadow, border-radius
❌ position: absolute/relative, float
❌ CSS gradients (linear-gradient, radial-gradient)
❌ display: flex/grid (use layout-mode instead)
❌ Combining background-image + background-color + opacity
❌ cursor, pointer-events
❌ JavaScript execution
```

### Component-First Architecture

1. **Level 1: Atomic Components** (C-001 to C-007)
   - Direct wrappers around HyUI primitives
   - Styled via CSS classes and `data-*` attributes
   - Examples: `c-container`, `c-label`, `c-button`, `c-progress`

2. **Level 2: Composite Components** (C-101 to C-110)
   - Combine Level 1 components
   - Single-purpose functional units
   - Examples: `c-form-field`, `c-stat-bar`, `c-list-item`

3. **Level 3: Widget Components** (C-201 to C-208)
   - Business logic wrappers
   - Reusable across pages/HUDs
   - Examples: `c-search-bar`, `c-nameplate`, `c-objective`

4. **Level 4: Pages & HUDs**
   - Full functional interfaces
   - Compose widgets and components
   - Examples: Character Selection Page, Quest Tracker HUD

### Styling Strategy

All visual distinction achieved through:
- **CSS Classes**: `.c-button`, `.widget-quest-entry`
- **Data Attributes**: `data-variant="primary"`, `data-state="selected"`
- **Inline Styles**: Layout properties (flexbox, grid, positioning)
- **Theme Variables**: `var(--lotr-gold)`, `var(--spacing-4)`

### HyUI Integration
All components must be implementable using the [HyUI HTML/CSS parser](https://github.com/Elliesaur/HyUI/blob/main/src/main/java/au/ellie/hyui/html/HtmlParser.java).

**Supported Technologies:**
- ✅ HTML5 structure  
- ✅ CSS3 styling (subset)
- ✅ Flexbox and Grid layouts
- ✅ Custom properties (CSS variables)
- ✅ Data attributes for state
- ✅ Basic animations & transitions

**Constraints:**
- ❌ No JavaScript execution
- ❌ No external resource loading  
- ❌ Limited CSS selectors
- ❌ Static layouts with server-driven updates

---

## 📋 Definition Template Structure

Each visual definition file follows this structure:

```markdown
# [System Name]

> **Spec Reference**: Link to functional spec
> **Component Dependencies**: Components used
> **Themes**: Theme requirements

## Overview
Brief description of the UI system.

## Structure
Layout hierarchy using component IDs

## HTML Examples
Complete HTML using only HyUI primitives + components

## Widget Definitions
Custom widgets (W-XXX-01, W-XXX-02, etc.)

## Component Usage
Table of components used with counts

## Dependencies
Data providers and event handlers

## Theme Customization
Base theme and LOTR theme variants

## Implementation Notes
HyUI-specific considerations, performance notes
```

---

## 🔗 Cross-References

### Related Architecture Specs
- [[SF-10-unified-ui-framework]] - UI Framework (if implemented)
- [[SF-09-text-styling-library]] - Text formatting
- [[../../00-Argonath-Specifications/00-Architecture/00-index|Architecture Index]] - Overall architecture

### Implementation Mapping
- **HTML Templates**: `projects/mods/*/src/main/resources/ui/*.html`
- **CSS Stylesheets**: `projects/mods/*/src/main/resources/ui/themes/*.css`
- **Component Java**: `projects/adapters/hytale-adapter/src/main/java/*/ui/`

---

## 📊 Implementation Status

| Category | Total | Complete | In Progress | Planned |
|----------|-------|----------|-------------|---------|
| **Themes** | 2 | 2 | 0 | 0 |
| **Component Library** | 1 | 1 | 0 | 0 |
| **Pages** | 12 | 12 | 0 | 0 |
| **HUD Elements** | 7 | 7 | 0 | 0 |
| **Widgets** | 1 | 1 | 0 | 0 |
| **TOTAL** | 23 | 23 | 0 | 0 |

### Coverage by Domain

| Domain | Specs with UI | Definitions Complete | Priority |
|--------|---------------|---------------------|----------|
| 00-Architecture | 1 | ✅ 100% | Core |
| 01-Warfare-Factions | 2 | ✅ 50% (Faction) | High |
| 02-Economy | 2 | ✅ 100% (Marketplace, Crafting) | High |
| 03-Social | 2 | ✅ 100% (Social Panel, Guild Management) | Medium |
| 04-Work-Roles | 1 | ✅ 100% (Crafting) | Low |
| 05-Quests | 4 | ✅ 75% (Tracker, Designer, Dialogue) | High |
| 06-Dungeons-Raids | 0 | - | Medium |
| 07-Combat | 2 | ✅ 100% (Combat HUD, Action Bar) | High |
| 08-World | 2 | ✅ 50% (Minimap) | Medium |
| 09-Character | 5 | ✅ 100% (Selection, Creation, Mounts, Inventory, Skill Tree) | High |
| 10-Communication | 1 | ✅ 100% (Chat Widget) | High |
| 99-Quality-Of-Life | 0 | - | - |

---

## 🛠️ Tools & Resources

### HyUI Documentation
- [GitHub Repository](https://github.com/Elliesaur/HyUI)
- HTML Parser capabilities
- CSS subset support

### Design Tools
- Figma wireframes (optional)
- Color palette generators
- Icon libraries for Middle-earth aesthetics

### Testing
- Browser-based prototyping
- In-game HyUI previewer
- Theme switcher for A/B testing

---

## 🚀 Next Steps

### ✅ Completed (Phase 1 - 15 items)
1. Component Library (20+ reusable components)
2. Hytale Base Theme (complete CSS)
3. LOTR Theme (medieval overrides)
4. Character Selection Page
5. Character Creation Page
6. Quest Tracker HUD
7. NPC Dialogue HUD
8. Marketplace Page
9. Faction Panel Page
10. Quest Designer Page (node-based editor)
11. Combat Frames HUD (player/target/party/boss)
12. Action Bar HUD (abilities, cooldowns, keybinds)
13. Minimap HUD (POI, navigation)
14. Mount System (collection, taming, mounted HUD)
15. Widget Catalog (documentation for 47 widgets)

### ✅ Completed (Phase 2 - 6 items)
1. **Guild Management Page** - Guild roster, ranks, permissions, bank (6 widgets: W-GUILD-01 to W-GUILD-06)
2. **Social Panel Page** - Friends list, party finder, ignore list, LFG board (6 widgets: W-SOCIAL-01 to W-SOCIAL-06)
3. **Inventory/Equipment Page** - 15 equipment slots, 4 bags, currency system (6 widgets: W-INVENTORY-01 to W-INVENTORY-06)
4. **Skill Tree Page** - PoE-style massive passive tree with 500+ nodes (6 widgets: W-SKILL-01 to W-SKILL-06)
5. **Crafting Page** - Recipe browser, crafting queue, material tracker (3 widgets: W-CRAFT-01 to W-CRAFT-03)
6. **Chat Widget** - Multi-channel chat with 8 channels (3 widgets: W-CHAT-01 to W-CHAT-03)

**Phase 2 Statistics:**
- 6 new visual definitions
- 27 new widgets (60+ total across project)
- ~5,800 lines of specifications
- 100% coverage of planned UI systems

### 🔲 Future Enhancements (Phase 3 - Optional)
- Quest Book Page (full quest log with filtering)
- Arena UI (PvP queue, ladder, rewards)
- Housing UI (furniture placement, decoration)
- World Map (large-scale navigation)
- Auction House (advanced marketplace features)
- Achievement Panel (categories, rewards, progress tracking)
- Raid Frames (40-player grid layout)
- Auction House Advanced (bidding, trends, analytics)
