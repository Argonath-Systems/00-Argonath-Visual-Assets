# Implementation Tracker - Remaining Phases

> Tracking document for Phases 2-6 of the UI implementation.
> **Status Legend**: [ ] Pending | [-] In Progress | [x] Complete

## Phase 2: Core Gameplay & HUD Elements
*Essential UI for basic gameplay interactions.*

### HUD - Combat & Status
- [ ] **Action Bar** (`hud/combat/action-bar.hyuiml`)
    - *Slots 1-10, Experience Bar, Latency Indicator*
    - CSS: `styles/modules/_hud.css`
- [ ] **Secondary Toolbar** (`hud/combat/secondary-toolbar.hyuiml`)
    - *Stance switching, Extra skills*
    - CSS: `styles/modules/_hud.css`
- [ ] **Combat Frames** (`hud/combat/combat-frames.hyuiml`)
    - *Player Health/Mana, Target Frame, Cast Bar*
    - CSS: `styles/modules/_hud.css`

### HUD - World & Navigation
- [ ] **Minimap** (`hud/world/minimap.hyuiml`)
    - *Circular map container, Zone Name, Weather Icon*
    - CSS: `styles/modules/_hud.css`
- [ ] **Compass** (`hud/world/compass.hyuiml`)
    - *Skyrim-style scrolling compass bar*
    - CSS: `styles/modules/_hud.css`

### HUD - Interaction
- [ ] **NPC Dialogue** (`hud/quest/npc-dialogue.hyuiml`)
    - *Dialogue text, Response options list*
    - CSS: `styles/modules/_widgets.css`
- [ ] **Quest Tracker** (`hud/quest/quest-tracker.hyuiml`)
    - *Active objectives list (right side)*
    - CSS: `styles/modules/_hud.css`

### Menus
- [ ] **Main Menu Pane** (`pages/main-menu/main-menu-pane.hyuiml`)
    - *ESC Menu, Settings, Logout buttons*
    - CSS: `styles/modules/_layouts.css`

---

## Phase 3: Character Management
*Core RPG systems for character development.*

- [ ] **Inventory & Equipment** (`pages/character/inventory-equipment.hyuiml`)
    - *Paper doll slots, Bag grid, Currency display*
    - CSS: `styles/modules/_inventory.css`
- [ ] **Skill Tree** (`pages/combat/skill-tree.hyuiml`)
    - *Branching talent nodes, Point counter*
    - CSS: `styles/modules/_forms.css`
- [ ] **Quest Book** (`pages/quest/quest-book.hyuiml`)
    - *Quest Log, Details View, Abandon/Track buttons*
    - CSS: `styles/modules/_widgets.css`
- [ ] **Crafting Station** (`pages/work/crafting-station.hyuiml`)
    - *Recipe list, Reagent requirements, Craft button*
    - CSS: `styles/modules/_economy.css`

---

## Phase 4: Social & Economy
*Multiplayer and trading interactions.*

- [ ] **Social Panel** (`pages/social/social-panel.hyuiml`)
    - *Friends list, Party management, Ignore list*
    - CSS: `styles/modules/_layouts.css`
- [ ] **Guild Management** (`pages/social/guild-management.hyuiml`)
    - *Roster, Ranks, Message of the Day*
    - CSS: `styles/modules/_layouts.css`
- [ ] **Chat Widget** (`hud/social/chat-widget.hyuiml`)
    - *Message log, Input field, Channel tabs*
    - CSS: `styles/modules/_hud.css`
- [ ] **Trade Window** (`pages/economy/trade-window.hyuiml`)
    - *2-player secure trade grid, Confirm logic*
    - CSS: `styles/modules/_economy.css`
- [ ] **Group Finder** (`pages/dungeon/group-finder.hyuiml`)
    - *Role selection, Activity list, Queue status*
    - CSS: `styles/modules/_layouts.css`

---

## Phase 5: World & Collections
*Exploration and achievement tracking.*

- [ ] **Mount Collection** (`pages/world/mount-collection.hyuiml`)
    - *Mount grid, 3D Preview, Summon button*
    - CSS: `styles/modules/_widgets.css`
- [ ] **Mount HUD** (`hud/world/mount-hud.hyuiml`)
    - *Mount stamina/health (Vehicle bar)*
    - CSS: `styles/modules/_hud.css`
- [ ] **Mount Radial** (`hud/world/mount-summon-radial.hyuiml`)
    - *Radial menu for quick summoning*
    - CSS: `styles/modules/_widgets.css`
- [ ] **Faction Panel** (`pages/faction/faction-panel.hyuiml`)
    - *Reputation bars per faction (Exalted, Revered...)*
    - CSS: `styles/modules/_widgets.css`
- [ ] **Achievements** (`pages/more/achievements-panel.hyuiml`)
    - *Category tree, Progress bars, Rewards*
    - CSS: `styles/modules/_widgets.css`

---

## Phase 6: Base Layouts
*Reusable layout templates required by pages above.*

- [ ] **Fullscreen Layout** (`layouts/fullscreen.hyuiml`)
- [ ] **Sidebar Layout** (`layouts/sidebar.hyuiml`)
- [ ] **Split Panel Layout** (`layouts/split-panel.hyuiml`)
- [ ] **Tabbed Page Layout** (`layouts/tabbed-page.hyuiml`)
- [ ] **Modal Page Layout** (`layouts/modal-page.hyuiml`)
- [ ] **Main Character Panel** (`layouts/main-character-panel.hyuiml`)
- [ ] **NPC Vendor** (`layouts/npc-vendor.hyuiml`)
- [ ] **Character Creation Wizard** (`layouts/character-creation-wizard.hyuiml`)
