# Comprehensive Implementation Plan

> Detailed technical specification for implementing the core UI systems of Lord of the Tales using HyUIML and Java.

## Global Technical Standards

These standards apply to **all** implementations below.

### CSS Architecture
*   **Theme Colors**: Use variables from `styles/tokens.css` (e.g., `var(--color-bg-dark)`, `var(--color-text-gold)`).
*   **Layouts**: Prefer `layout-mode` (flex) over absolute positioning.
*   **Spacing**: Use standard `gap`, `padding`, and `margin` values defined in tokens (4, 8, 16, 24).

### HyUIML inclusions
*   **Inclusion**: Use `{{@componentName:param=val}}` for reusable pieces.
*   **Conditionals**: Use `{{#if condition}}` for state-dependent UI.
*   **Lists**: Use `{{#each list}}` for dynamic collections.

### Java Backend
*   **Builders**: Use `PageBuilder`, `GroupBuilder`, etc. from HyUI API.
*   **Template Processor**: Always populate a `TemplateProcessor` with data before building.
*   **Events**: ID-based event listeners (`addEventListener("btn-id", ...)`)

---

## 1. Character Selection Screen

**Reference**: `pages/character/character-selection.definition.md`

### 1.1 HyUIML Structure (`visual/pages/character/character-selection.hyuiml`)

```html
<style>
    .character-card { anchor-width: 200; anchor-height: 300; background-color: #000000(0.5); padding: 10; margin-bottom: 10; }
    .character-card:hover { background-color: #ffffff(0.1); }
    .card-avatar { anchor-width: 180; anchor-height: 180; margin-bottom: 10; }
    .selected { border: 2 #ffd700; }
</style>

<div class="page-overlay">
    <div class="container" data-hyui-title="SELECT CHARACTER" style="anchor-width: 800; anchor-height: 550;">
        <div class="container-contents">
            <div class="character-grid" style="layout-mode: leftcenterwrap; gap: 16;">
                {{#each characters}}
                <div class="character-card {{#if isSelected}}selected{{/if}}" id="char-card-{{$id}}">
                    <img class="card-avatar" src="{{$avatarUrl}}" />
                    <p style="font-size: 18; font-weight: bold; text-align: center;">{{$name}}</p>
                    <p style="color: #aaaaaa; text-align: center;">Lvl {{$level}} {{$race}}</p>
                    <p style="color: #888888; text-align: center; margin-bottom: 10;">{{$origin}}</p>
                    <button id="btn-select-{{$id}}" class="c-button secondary">Select</button>
                </div>
                {{/each}}
                
                <div class="character-card create-new" id="btn-create-new">
                    <p style="font-size: 48; color: #ffd700; text-align: center; margin-top: 80;">+</p>
                    <p style="font-size: 20; text-align: center; margin-top: 20;">CREATE NEW</p>
                </div>
            </div>
            
            <div class="selection-footer" style="layout-mode: left; margin-top: 20; height: 50;">
                <div style="flex-weight: 1; layout-mode: left;">
                    <p style="margin-right: 20;">Selected: {{$selectedName}}</p>
                    <p style="color: #aaaaaa;">Last played: {{$lastPlayed}}</p>
                </div>
                <div style="layout-mode: right; gap: 10;">
                    <button id="btn-delete" class="c-button danger">Delete Character</button>
                    <button id="btn-enter" class="c-button primary">Enter World</button>
                </div>
            </div>
        </div>
    </div>
</div>
```

### 1.2 Java Implementation

```java
public void openCharacterSelection(PlayerRef player, List<CharacterData> characters) {
    TemplateProcessor template = new TemplateProcessor();
    template.setVariable("characters", characters);
    // ... set logic for selected character ...

    PageBuilder.pageForPlayer(player)
        .withTitle("Lord of the Tales")
        .fromTemplate("visual/pages/character/character-selection.hyuiml", template)
        // Event Listeners
        .addEventListener("btn-create-new", CustomUIEventBindingType.Activating, (data, ctx) -> {
            ctx.close();
            openCharacterCreation(player);
        })
        .addEventListener("btn-enter", CustomUIEventBindingType.Activating, (data, ctx) -> {
             // Enter world logic
        })
        .open(store);
}
```

---

## 2. Character Creation Screen

**Reference**: `pages/character/character-creation.definition.md`

### 2.1 HyUIML Structure (`visual/pages/character/character-creation.hyuiml`)

**Strategy**: Use conditional rendering for steps (1-4) within a single page, rather than rebuilding the page for each step.

```html
<style>
    .step-indicator { layout-mode: left; height: 40; margin-bottom: 20; }
    .step { color: #888888; padding: 10; }
    .step.active { color: #ffd700; font-weight: bold; border-bottom: 2 #ffd700; }
    .race-option { width: 100; height: 120; margin: 10; background-color: #000000(0.3); }
    .race-option:hover { background-color: #ffffff(0.1); }
</style>

<div class="page-overlay">
    <div class="container" data-hyui-title="CREATE YOUR CHARACTER" style="anchor-width: 900; anchor-height: 650;">
        <div class="container-contents">
            <!-- Step Navigation -->
            <div class="step-indicator">
                <div class="step {{#if step == 1}}active{{/if}}">1. Race</div>
                <div class="step {{#if step == 2}}active{{/if}}">2. Origin</div>
                <!-- ... -->
            </div>

            <!-- Step 1: Race Selection -->
            {{#if step == 1}}
            <div class="layout-split-panel" style="layout-mode: left;">
                <div class="selection-panel" style="flex-weight: 1;">
                     <p class="panel-title">CHOOSE RACE</p>
                     <div class="race-grid" style="layout-mode: leftcenterwrap;">
                         {{#each races}}
                         <div id="select-race-{{$id}}" class="race-option">
                             <img src="{{$icon}}" style="width: 64; height: 64; margin-top: 10; margin-left: 18;" />
                             <p style="text-align: center; margin-top: 10;">{{$name}}</p>
                         </div>
                         {{/each}}
                     </div>
                </div>
                <div class="preview-panel" style="flex-weight: 1; margin-left: 20;">
                     <!-- Preview details... -->
                </div>
            </div>
            {{/if}}

            <!-- Step 2, 3, 4 logic... -->

            <!-- Footer Navigation -->
            <div class="footer" style="layout-mode: left; margin-top: auto;">
                 <button id="btn-back" class="c-button secondary">Back</button>
                 <div style="flex-weight: 1;"></div>
                 <button id="btn-next" class="c-button primary">Next</button>
            </div>
        </div>
    </div>
</div>
```

### 2.2 Java Implementation

```java
// Maintain state in a session object or user metadata
public void updateCreationPage(PlayerRef player, CreationSession session) {
    TemplateProcessor template = new TemplateProcessor();
    template.setVariable("step", session.getCurrentStep());
    template.setVariable("races", RaceRegistry.getAll());
    // ... set other variables ...

    // Use updatePage() if already open, or open() if new
}
```

---

## 3. Marketplace

**Reference**: `pages/economy/marketplace.definition.md`

### 3.1 HyUIML Structure (`visual/pages/economy/marketplace.hyuiml`)

**Strategy**: Heavy use of `TabNavigationBuilder` (native tabs) or custom tab logic via template variables. Native tabs are preferred for performance.

```html
<div class="page-overlay">
    <div class="container" data-hyui-title="MARKETPLACE - Bree" style="anchor-width: 900; anchor-height: 650;">
        <div class="container-contents">
            
            <!-- Native Tab Navigation -->
            <nav id="market-tabs" class="tabs" 
                 data-tabs="browse:Browse,my-auctions:My Auctions,sell:Sell Item" 
                 data-selected="browse">
            </nav>

            <!-- Browse Tab Content -->
            <div class="tab-content" data-hyui-tab-id="browse" style="layout-mode: top; height: 100%;">
                
                <!-- Search & Filters -->
                <div class="filter-bar" style="layout-mode: left; height: 40; margin-bottom: 10;">
                    <input id="search-query" type="text" placeholder="Search..." style="width: 200;" />
                    <button id="btn-search">🔍</button>
                    <select id="filter-category" value="All">
                         <option value="All">All Categories</option>
                         <option value="Weapons">Weapons</option>
                         <!-- ... -->
                    </select>
                </div>

                <!-- Listings Table -->
                <div class="listing-table" style="flex-weight: 1; background-color: #000000(0.3);">
                    <!-- Header -->
                    <div style="layout-mode: left; height: 30; background-color: #ffffff(0.1);">
                        <p style="width: 300;">Item</p>
                        <p style="width: 100;">Seller</p>
                        <p style="width: 100;">Price</p>
                    </div>
                    
                    <!-- Rows (Loop) -->
                    {{#each listings}}
                    <div class="listing-row" style="layout-mode: left; height: 40; border-bottom: 1 #444;">
                         <!-- Item Icon + Name -->
                        <span class="item-icon" data-hyui-item-id="{{$itemId}}"></span>
                        <p style="width: 250; margin-left: 10;">{{$itemName}}</p>
                        <p style="width: 100;">{{$sellerName}}</p>
                        <p style="width: 100;">{{$price}}g</p>
                        <button id="btn-view-{{$id}}">View</button>
                    </div>
                    {{/each}}
                </div>
            </div>

            <!-- Sell Tab Content -->
            <div class="tab-content" data-hyui-tab-id="sell">
                 <!-- Drag and drop zone, form fields -->
            </div>

        </div>
    </div>
</div>
```

---

## 4. Main UI (HUD)

**Reference**: `hud/core/main-hud.definition.md`

### 4.1 HyUIML Structure (`visual/hud/core/main-hud.hyuiml`)

**Strategy**: Root container with absolute/relative positioning for layers. Uses `@component` to include sub-widgets.

```html
<style>
    .hud-layer { position: absolute; } /* Conceptual - mapped to anchors */
    /* Use specific layout-mode and anchors for positioning */
</style>

<div class="hud-main-container" style="anchor-width: 100%; anchor-height: 100%;">
    
    <!-- Top Left: Player/Party -->
    <div class="hud-layer top-left" style="anchor-top: 20; anchor-left: 20;">
        {{@widget:player-frame}}
        {{@widget:party-frames}}
    </div>

    <!-- Top Center: Compass -->
    <div class="hud-layer top-center" style="anchor-top: 10; anchor-left: 50%; anchor-margin-left: -300;">
        <!-- Include Compass Component (Skyrim style) -->
        {{@widget:compass}} 
    </div>

    <!-- Top Right: Minimap & Quest -->
    <div class="hud-layer top-right" style="anchor-top: 20; anchor-right: 20; layout-mode: top;">
        {{@widget:minimap}}
        <div style="height: 20;"></div>
        {{@widget:quest-tracker}}
    </div>

    <!-- Bottom Center: Action Bar -->
    <div class="hud-layer bottom-center" style="anchor-bottom: 20; anchor-left: 50%; anchor-margin-left: -250;">
        {{@widget:action-bar}}
    </div>

    <!-- Contextual Layers (Hidden by default, toggled via state) -->
    {{#if isMounted}}
    <div class="hud-layer center" style="anchor-top: 50%; anchor-left: 50%;">
         {{@widget:mount-hud}}
    </div>
    {{/if}}

</div>
```

### 4.2 Component Inclusion Logic

Java `TemplateProcessor` must register these components:

```java
template.registerComponent("compass", FileUtil.read("visual/hud/world/compass.hyuiml"));
template.registerComponent("action-bar", FileUtil.read("visual/hud/combat/action-bar.hyuiml"));
// ... etc
```

---

## 5. Quest Editor

**Reference**: `pages/quest/quest-designer.definition.md`

### 5.1 HyUIML Structure (`visual/pages/quest/quest-designer.hyuiml`)

**Strategy**: Complex layout. A flexible canvas area is hard in pure HTML/CSS without JS. We will simulate it using a large scrolling container or specific HyUI canvas widgets once available. For now, absolute positioning of nodes within a container.

```html
<div class="page-overlay">
    <div class="container fullscreen" data-hyui-title="QUEST DESIGNER">
        <div class="container-contents" style="layout-mode: left;">
            
            <!-- Left: Node Palette -->
            <div class="node-palette" style="width: 200; background-color: #222; padding: 10;">
                <p>NODE PALETTE</p>
                <button id="btn-add-objective" class="palette-item">Objective Node</button>
                <button id="btn-add-dialogue" class="palette-item">Dialogue Node</button>
                <!-- ... -->
            </div>

            <!-- Center: Canvas (Simulated) -->
            <div class="quest-canvas" style="flex-weight: 1; background-color: #1a1a1a; overflow: scroll;">
                <!-- Nodes are rendered absolute based on their X/Y coordinates -->
                <div class="canvas-content" style="anchor-width: 2000; anchor-height: 2000;">
                    {{#each nodes}}
                    <div class="quest-node type-{{$type}}" 
                         style="anchor-left: {{$x}}; anchor-top: {{$y}}; width: 150; height: 100; background-color: #333; border: 1 #666;">
                        <p style="background-color: #444;">{{$title}}</p>
                        <p>{{$shortDesc}}</p>
                        <button id="btn-edit-node-{{$id}}" style="font-size: 10;">Edit</button>
                    </div>
                    {{/each}}
                    
                    <!-- Note: Connecting lines are difficult in standard layout. 
                         May need custom drawing widget or simplified visual rep. -->
                </div>
            </div>

            <!-- Right: Properties Panel -->
            <div class="properties-panel" style="width: 300; background-color: #222; padding: 10;">
                <p>PROPERTIES</p>
                {{#if selectedNode}}
                    <label>Title</label>
                    <input type="text" value="{{$selectedNode.title}}" />
                    <!-- Dynamic form based on node type -->
                {{else}}
                    <p>Select a node to edit properties</p>
                {{/if}}
            </div>

        </div>
    </div>
</div>
```

### 5.2 Java Layout Logic

Since a visual node editor requires drag-and-drop which might be limited in HyUI v0.6.0, the implementation might rely on clicking a node to "pickup" and clicking again to "place" (updating X/Y coordinates in the model and re-rendering).
