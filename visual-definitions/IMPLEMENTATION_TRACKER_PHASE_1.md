# Implementation Checklist

> Development checklist for core UI systems. 
> **Note**: Do not use `<style>` blocks or inline styles in HyUIML. Use classes defined in `styles/modules/*.css`.

## Reference Documentation
- **Attributes & Tags**: `D:\Gaming\HyUI\docs\hyuiml.md`
- **Template Logic**: `D:\Gaming\HyUI\docs\template-processor.md`
- **Builder API**: `D:\Gaming\HyUI\docs\page-building.md`

---

## 1. Character Selection Screen ✅

**Definition**: `visual/pages/character/character-selection.definition.md`
**Output File**: `visual/pages/character/character-selection.hyuiml`
**CSS Module**: `styles/modules/_character.css`
**Status**: ✅ COMPLETE (2026-01-24)

### Implementation Steps
- [x] **Container Setup**
    - Use `.page-overlay` wrapper class.
    - Use `.container` class with `data-hyui-title="SELECT CHARACTER"`.
    - Set specific dimensions using `style="anchor-width: 800; anchor-height: 550;"` (or CSS class).

- [x] **Character Grid**
    - Create a wrapper `div` with class `.character-grid`.
    - Use `{{#each characters}}` loop.
    - Inside loop, create `div` with class `.character-card` and dynamic ID `id="char-card-{{$id}}"`.
    - Use `{{#if isSelected}}` to toggle `.selected` class on the card.
    - **Attributes**: `data-id="{{$id}}"` for event tracking.

- [x] **Character Card Content**
    - `img` tag with `src="{{$avatarUrl}}"`.
    - `p` tags for `{{$name}}`, `{{$level}}`, `{{$race}}`, `{{$origin}}`.
    - `input type="checkbox"` for selection indicator.

- [x] **"Create New" Card**
    - Add a static card inside the grid (or outside loop).
    - `div` with class `.character-card .create-new`.
    - ID `btn-create-new` for click event.

- [x] **Footer Panel**
    - Create `div` with class `.selection-footer`.
    - Display `{{$selectedName}}` and `{{$lastPlayed}}`.
    - **Actions**:
        - `button` ID `btn-delete` (Class: `.c-button .danger`).
        - `button` ID `btn-enter` (Class: `.c-button .primary`).

### Template Variables
- `characters` (List of objects): `id`, `name`, `level`, `race`, `origin`, `avatarUrl`, `isSelected`.
- `selectedName` (String).
- `lastPlayed` (String).

### Java Events
- `btn-select-{id}`: Updates selection state.
- `btn-create-new`: Navigates to Character Creation.
- `btn-delete`: Opens confirmation modal.
- `btn-enter`: Request join world.

---

## 2. Character Creation Screen

**Definition**: `visual/pages/character/character-creation.definition.md`
**Output File**: `visual/pages/character/character-creation.hyuiml`
**CSS Module**: `styles/modules/_character.css`

### Implementation Steps
- [ ] **Page State Management**
    - Use a single HyUIML file.
    - Control steps visibility using `{{#if step == 1}}`, `{{#if step == 2}}`, etc.

- [ ] **Step Indicator**
    - `div` with class `.step-indicator`.
    - Sub-elements `.step` with conditional class `.active` based on `{{$step}}`.

- [ ] **Step 1: Race Selection**
    - Wrap in `{{#if step == 1}}`.
    - Use layout class `.layout-split-panel`.
    - **Left Panel**: `.selection-panel`.
        - Grid of races using `{{#each races}}`.
        - Class `.race-option` with ID `select-race-{{$id}}`.
    - **Right Panel**: `.preview-panel`.
        - Show preview image and description variables.

- [ ] **Navigation Bar**
    - Fixed bottom footer `div`.
    - `button` ID `btn-back` (Class: `.c-button .secondary`).
    - `button` ID `btn-next` (Class: `.c-button .primary`).

### Template Variables
- `step` (Integer): Current step number (1-3).
- `races` (List): Available options.
- `selectedRace` (Object): Details for preview panel.

### Java Events
- `btn-next`: Advances step or finishes creation.
- `btn-back`: Goes to previous step or returns to selection.
- `select-race-{id}`: Selects race variable.

---

## 3. Marketplace

**Definition**: `visual/pages/economy/marketplace.definition.md`
**Output File**: `visual/pages/economy/marketplace.hyuiml`
**CSS Module**: `styles/modules/_economy.css`

### Implementation Steps
- [ ] **Tab Navigation**
    - Use `<nav class="tabs">`.
    - Attributes:
        - `id="market-tabs"`
        - `data-tabs="browse:Browse,sell:Sell,bids:My Bids"`
        - `data-selected="browse"` (or variable).

- [ ] **Browse Tab Content**
    - `div` with class `.tab-content` and `data-hyui-tab-id="browse"`.
    - **Filters**:
        - `input` ID `search-query`.
        - `button` ID `btn-search` (Icon only).
        - `select` ID `filter-category` with `<option>` children.
    - **Listing Table**:
        - `div` class `.listing-table`.
        - Use `{{#each listings}}` for rows.
        - Rows include `<span class="item-icon" data-hyui-item-id="{{$itemId}}">`.
        - `button` ID `btn-view-{{$id}}` for details.

- [ ] **Sell Tab Content**
    - `div` with class `.tab-content` and `data-hyui-tab-id="sell"`.
    - Drag-and-drop slot or inventory grid selection.
    - Input fields for Price and Duration.

### Template Variables
- `listings` (List): Market entries.
- `currentBid`, `buyout`, `timeRemaining` (for selected item).
- `userGold` (Display only).

### Java Events
- `btn-search`: Triggers backend search query.
- `btn-view-{id}`: Selects item and updates sidebar details.
- `btn-bid`: Places bid.
- `btn-buyout`: Executes purchase.

---

## 4. Main UI (HUD)

**Definition**: `visual/hud/core/main-hud.definition.md`
**Output File**: `visual/hud/core/main-hud.hyuiml`
**CSS Module**: `styles/modules/_hud.css`

### Implementation Steps
- [ ] **Root Container**
    - `div` class `.hud-main-container`.
    - Use absolute anchoring for full screen overlay (`anchor-width: 100%`).

- [ ] **Layer Components (Inclusions)**
    - Use `{{@componentName}}` syntax for modularity.
    - **Top Left**: `div` class `.hud-layer .top-left`.
        - Include `{{@player-frame}}` and `{{@party-frames}}`.
    - **Top Center**: `div` class `.hud-layer .top-center`.
        - Include `{{@compass}}` (Skyrim style).
    - **Top Right**: `div` class `.hud-layer .top-right`.
        - Include `{{@minimap}}` and `{{@quest-tracker}}`.
    - **Bottom Center**: `div` class `.hud-layer .bottom-center`.
        - Include `{{@action-bar}}`.

- [ ] **Contextual Layers**
    - Wrap conditional widgets in `{{#if ...}}`.
    - `{{@mount-hud}}` only if `isMounted`.
    - `{{@loot-window}}` only if `isLooting`.

### Required Component Registrations
- Ensure Java `TemplateProcessor` registers: `compass`, `minimap`, `player-frame`, `action-bar`, etc.

---

## 5. Quest Editor (Admin)

**Definition**: `visual/pages/quest/quest-designer.definition.md`
**Output File**: `visual/pages/quest/quest-designer.hyuiml`
**CSS Module**: `styles/modules/_admin.css`

### Implementation Steps
- [ ] **Canvas Layout**
    - `div` class `.quest-designer`.
    - **Sidebar**: `.node-palette` with draggable/clickable buttons for node types.
    - **Canvas Area**: `div` class `.quest-canvas`.
        - Use variables to render existing nodes.
        - Loop `{{#each nodes}}`.
        - Render nodes as absolute positioned `div`s using `style="anchor-left: {{$x}}; anchor-top: {{$y}};"`.
    - **Properties Panel**: `.properties-panel` on the right.

- [ ] **Node Rendering**
    - Class `.quest-node`.
    - Dynamic class based on type: `.type-{{$type}}`.
    - `button` ID `btn-edit-node-{{$id}}` inside each node.

### Template Variables
- `nodes` (List): Objects with x, y, title, type.
- `selectedNode` (Object): Focused node for properties panel.

### Java Events
- `btn-add-objective`: creating new nodes.
- `btn-edit-node-{id}`: Selects node for editing.
- `btn-save`: Serializes graph to JSON.
