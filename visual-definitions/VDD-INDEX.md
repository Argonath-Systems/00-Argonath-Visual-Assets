# Visual Definition Documents - Index

> Master index of all HyUIML visual definition documents for Lord of the Tales.

## Overview

This directory contains **Visual Definition Documents (VDD)** that define the structure, layout, and behavior of all UI elements before implementation in HyUIML.

**Naming Convention**: `${name}.definition.md`

## Document Structure

Each VDD contains:
- **Context**: Domain, spec reference, type, layout
- **Trigger**: How the UI is opened
- **Dimensions**: Size and positioning
- **ASCII Wireframe**: Visual layout representation
- **Structure**: HyUIML element hierarchy
- **Components Used**: Reusable widgets/components
- **Data Bindings**: Template variables
- **Interactions**: User events and actions
- **States**: Different UI states
- **Styling Notes**: Theme and appearance guidelines

---

## 📐 Layouts (9 files)

Base layout templates used across pages:

### Generic Layouts
| File | Purpose |
|------|---------|
| [fullscreen.definition.md](layouts/fullscreen.definition.md) | Centered 80%×90% container |
| [sidebar.definition.md](layouts/sidebar.definition.md) | 70/30 main + sidebar split |
| [split-panel.definition.md](layouts/split-panel.definition.md) | 50/50 equal panels |
| [tabbed-page.definition.md](layouts/tabbed-page.definition.md) | Tab navigation + content |
| [modal-page.definition.md](layouts/modal-page.definition.md) | Small centered dialog |

### Specialized Layouts
| File | Purpose |
|------|---------|
| [main-character-panel.definition.md](layouts/main-character-panel.definition.md) | Master tabbed panel (Inventory, Quest, Social, Faction, Map, Work, Dungeon, PvP) |
| [character-creation-wizard.definition.md](layouts/character-creation-wizard.definition.md) | Multi-step wizard with progress indicator |
| [marketplace.definition.md](layouts/marketplace.definition.md) | Auction house (Buy/Sell/My Bids) |
| [npc-vendor.definition.md](layouts/npc-vendor.definition.md) | NPC shop (Buy/Sell/Buyback) |

---

## 📄 Pages (16 files)

### Main Menu
| File | Purpose |
|------|---------|
| [main-menu-pane.definition.md](pages/main-menu/main-menu-pane.definition.md) | ESC menu overlay |

### Character
| File | Purpose |
|------|---------|
| [character-selection.definition.md](pages/character/character-selection.definition.md) | Multi-character picker |
| [character-creation.definition.md](pages/character/character-creation.definition.md) | Race/appearance wizard |
| [inventory-equipment.definition.md](pages/character/inventory-equipment.definition.md) | Inventory page |

### Quest
| File | Purpose |
|------|---------|
| [quest-book.definition.md](pages/quest/quest-book.definition.md) | Quest journal |
| [quest-designer.definition.md](pages/quest/quest-designer.definition.md) | Admin quest editor |

### Social
| File | Purpose |
|------|---------|
| [social-panel.definition.md](pages/social/social-panel.definition.md) | Friends & party |
| [guild-management.definition.md](pages/social/guild-management.definition.md) | Guild interface |

### Economy
| File | Purpose |
|------|---------|
| [marketplace.definition.md](pages/economy/marketplace.definition.md) | Auction house |
| [trade-window.definition.md](pages/economy/trade-window.definition.md) | P2P trading |

### Faction
| File | Purpose |
|------|---------|
| [faction-panel.definition.md](pages/faction/faction-panel.definition.md) | Reputation standings |

### World
| File | Purpose |
|------|---------|
| [mount-collection.definition.md](pages/world/mount-collection.definition.md) | Mount gallery |

### Work
| File | Purpose |
|------|---------|
| [crafting-station.definition.md](pages/work/crafting-station.definition.md) | Crafting interface |

### Combat
| File | Purpose |
|------|---------|
| [skill-tree.definition.md](pages/combat/skill-tree.definition.md) | Passive skill tree |

### Dungeon
| File | Purpose |
|------|---------|
| [group-finder.definition.md](pages/dungeon/group-finder.definition.md) | LFG tool |

### More (Collections)
| File | Purpose |
|------|---------|
| [achievements-panel.definition.md](pages/more/achievements-panel.definition.md) | Achievement browser |

---

## 🎮 HUD Elements (9 files)

### Core
| File | Purpose |
|------|---------|
| [main-hud.definition.md](hud/core/main-hud.definition.md) | Root HUD container |

### Combat
| File | Purpose |
|------|---------|
| [action-bar.definition.md](hud/combat/action-bar.definition.md) | Primary ability bar |
| [secondary-toolbar.definition.md](hud/combat/secondary-toolbar.definition.md) | Extra ability bar |
| [combat-frames.definition.md](hud/combat/combat-frames.definition.md) | Health/mana frames |

### Quest
| File | Purpose |
|------|---------|
| [quest-tracker.definition.md](hud/quest/quest-tracker.definition.md) | Objective tracker |
| [npc-dialogue.definition.md](hud/quest/npc-dialogue.definition.md) | Dialogue interface |

### World
| File | Purpose |
|------|---------|
| [minimap.definition.md](hud/world/minimap.definition.md) | World minimap |
| [mount-hud.definition.md](hud/world/mount-hud.definition.md) | Mount controls |
| [compass.definition.md](hud/world/compass.definition.md) | Skyrim-style compass bar |
| [mount-summon-radial.definition.md](hud/world/mount-summon-radial.definition.md) | Quick mount selection wheel |

### Social
| File | Purpose |
|------|---------|
| [chat-widget.definition.md](hud/social/chat-widget.definition.md) | Chat interface |

---

## 📊 Summary Statistics

| Category | Count |
|----------|-------|
| Layouts (Generic) | 5 |
| Layouts (Specialized) | 4 |
| Pages | 16 |
| HUD Elements | 11 |
| **Total VDDs** | **36** |

---

## Next Steps

1. **Review VDDs** for completeness and accuracy
2. **Create component definitions** for reusable widgets
3. **Implement CSS tokens** in `styles/tokens.css`
4. **Begin HyUIML implementation** following VDD specifications

---

## Related Documents

- [IMPLEMENTATION_PLAN.md](IMPLEMENTATION_PLAN.md) - Master implementation plan
- [styles/tokens.css](styles/tokens.css) - Design tokens
- [02-lotr-theme.md](02-lotr-theme.md) - Theme documentation
