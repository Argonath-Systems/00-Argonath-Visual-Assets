---
id: c2-container
title: "C2: Container Diagram"
tags:
  - architecture
  - c4
  - container
  - level2
created: 2026-01-17
updated: 2026-01-17
---

# C2: Container Diagram

> [!abstract] Overview
> The Container diagram shows the high-level technical building blocks of the **Argonath Systems** system. Each container is a separately deployable/runnable unit that executes code or stores data.

---

## Container Diagram

```mermaid
C4Container
    title Container Diagram - Argonath Systems

    Person(player, "Player", "Hytale player on LOTR server")

    System_Boundary(lotr, "Argonath Systems System") {
        Container(lotr_core, "LOTR Core", "Java", "Full Lord of the Rings experience: World Gen, Combat, Factions, Quests")
        
        Container(sm_quest_book, "Quest Book Lite", "Java/Standalone Mod", "Quest journal and tracking UI")
        Container(sm_loot_engine, "Loot Table Engine", "Java/Standalone Mod", "Configurable randomized loot")
        Container(sm_poe_items, "PoE Item System", "Java/Standalone Mod", "Affixes, sockets, crafting")
        Container(sm_passive_tree, "Passive Skill Tree", "Java/Standalone Mod", "1000+ node skill tree")
        Container(sm_work_system, "Work System", "Java/Standalone Mod", "Jobs, professions, gathering")
        Container(sm_accessories, "Accessories System", "Java/Standalone Mod", "Rings, amulets, belts")
        Container(sm_races, "Race Manager", "Java/Standalone Mod", "Character races and profiles")
        Container(sm_marketplace, "Marketplace", "Java/Standalone Mod", "Trading and auctions")
        Container(sm_mounts, "Mount System", "Java/Standalone Mod", "Taming and riding")
        Container(sm_dynamic_quest, "Dynamic Quests", "Java/Standalone Mod", "Procedural quest generation")
        Container(sm_quest_tracker, "Quest Tracker UI", "Java/Standalone Mod", "HUD for quests")
        Container(sm_housing, "Housing System", "Java/Standalone Mod", "Player housing and plots")
        Container(sm_realm_cmd, "Realm Command", "Java/Standalone Mod", "Admin and server tools")
        Container(sm_skill_gem, "Skill Gem System", "Java/Standalone Mod", "Socketable skill gems")
        Container(sm_reward_bal, "Reward Balancer", "Java/Standalone Mod", "Dynamic reward scaling")
        
        Container(sf_condition, "Condition Framework", "Java/Framework", "Composable condition evaluation")
        Container(sf_objective, "Objective Tracking", "Java/Framework", "Goal progress tracking")
        Container(sf_core, "Core Library", "Java/Framework", "Utilities: WeightedSelector, RateLimiter")
        Container(sf_accessor, "Accessor API", "Java/Framework", "Platform-agnostic interfaces")
        Container(sf_stats, "Stats Library", "Java/Framework", "Numeric stats management")
        Container(sf_affix, "Affix Framework", "Java/Framework", "Item affix management")
        Container(sf_bauble, "Bauble Slots API", "Java/Framework", "Extra equipment slots")
        
        Container(sa_hytale, "Hytale Adapter", "Java/Adapter", "ONLY Hytale imports here")
    }

    System_Ext(hytale, "Hytale Engine", "Game platform")
    ContainerDb(database, "Database", "SQLite/MySQL", "Persistent game data")

    Rel(player, lotr_core, "Plays", "Game Client")
    
    Rel(lotr_core, sm_quest_book, "Uses")
    Rel(lotr_core, sm_loot_engine, "Uses")
    Rel(lotr_core, sm_poe_items, "Uses")
    Rel(lotr_core, sm_passive_tree, "Uses")
    Rel(lotr_core, sm_work_system, "Uses")
    Rel(lotr_core, sm_accessories, "Uses")
    Rel(lotr_core, sm_races, "Uses")
    Rel(lotr_core, sm_marketplace, "Uses")
    Rel(lotr_core, sm_mounts, "Uses")
    
    Rel(sm_quest_book, sf_condition, "Uses")
    Rel(sm_quest_book, sf_objective, "Uses")
    Rel(sm_loot_engine, sf_condition, "Uses")
    Rel(sm_poe_items, sf_core, "Uses")
    Rel(sm_poe_items, sf_stats, "Uses")
    Rel(sm_poe_items, sf_affix, "Uses")
    Rel(sm_work_system, sf_accessor, "Uses")
    Rel(sm_accessories, sf_bauble, "Uses")
    Rel(sm_accessories, sf_stats, "Uses")
    Rel(sm_races, sf_stats, "Uses")
    Rel(sm_passive_tree, sf_stats, "Uses")
    
    Rel(sf_condition, sf_core, "Uses")
    Rel(sf_objective, sf_condition, "Uses")
    Rel(sf_core, sf_accessor, "Uses")
    Rel(sf_stats, sf_accessor, "Uses")
    Rel(sf_affix, sf_stats, "Uses")
    Rel(sf_bauble, sf_accessor, "Uses")
    
    Rel(sf_accessor, sa_hytale, "Implemented by")
    Rel(sa_hytale, hytale, "Calls", "Hytale API")
    Rel(sa_hytale, database, "Reads/Writes", "JDBC")
```

---

## Text-Based Container Diagram

```
┌─────────────────────────────────────────────────────────────────────────────────────────┐
│                                  ARGONATH SYSTEMS SYSTEM                               │
├─────────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                         │
│  ┌───────────────────────────────────────────────────────────────────────────────────┐ │
│  │                            LOTR CORE (Full Experience)                            │ │
│  │                                                                                   │ │
│  │   World Gen │ Combat │ Factions │ Guilds │ Navigation │ NPCs │ Marketplace       │ │
│  │                                                                                   │ │
│  └───────────────────────────────────────────────────────────────────────────────────┘ │
│                                          │                                              │
│                                          ▼                                              │
│  ┌───────────────────────────────────────────────────────────────────────────────────┐ │
│  │                         STANDALONE MODS (CurseForge)                              │ │
│  │                           ** ZERO HYTALE IMPORTS **                               │ │
│  ├───────────────────────────────────────────────────────────────────────────────────┤ │
│  │                                                                                   │ │
│  │  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌─────────────┐ │ │
│  │  │Quest Book   │ │Loot Table   │ │PoE Item     │ │Passive Skill│ │Work System  │ │ │
│  │  │Lite         │ │Engine       │ │System       │ │Tree         │ │             │ │ │
│  │  │             │ │             │ │             │ │             │ │             │ │ │
│  │  │• Quest UI   │ │• Weighted   │ │• Affixes    │ │• 1000+ nodes│ │• Jobs       │ │ │
│  │  │• Journal    │ │  drops      │ │• Sockets    │ │• Keystones  │ │• Workbenches│ │ │
│  │  │• Tracking   │ │• Conditions │ │• Currencies │ │• Masteries  │ │• Gathering  │ │ │
│  │  └──────┬──────┘ └──────┬──────┘ └──────┬──────┘ └──────┬──────┘ └──────┬──────┘ │ │
│  │         │               │               │               │               │        │ │
│  │  ┌──────┴───────────────┴───────────────┴───────────────┴───────────────┴──────┐ │ │
│  │  │  Accesories   │  Race Manager  │  Marketplace  │  Mount System  │  Quests   │ │ │
│  │  └─────────────────────────────────────────────────────────────────────────────┘ │ │
│  │                                          │                                        │ │
│  └──────────────────────────────────────────┼────────────────────────────────────────┘ │
│                                             │                                           │
│                                             ▼                                           │
│  ┌───────────────────────────────────────────────────────────────────────────────────┐ │
│  │                         STANDALONE FRAMEWORK                                      │ │
│  │                           ** ZERO HYTALE IMPORTS **                               │ │
│  ├───────────────────────────────────────────────────────────────────────────────────┤ │
│  │                                                                                   │ │
│  │  ┌─────────────────────────────────────────────────────────────────────────────┐ │ │
│  │  │  SF-05: Stats Library          │   SF-06: Bauble Slots API                 │ │ │
│  │  │  • Numeric stats management    │   • Custom equipment slots                │ │ │
│  │  │  • Modifiers & Formulas        │   • Slot visibility & rules               │ │ │
│  │  └────────────────────────────────┴───────────────────────────────────────────┘ │ │
│  │                                                                                   │ │
│  │  ┌─────────────────────────────────────────────────────────────────────────────┐ │ │
│  │  │  SF-03: Condition Framework    │   SF-04: Objective Tracking Library       │ │ │
│  │  │  • Composable AND/OR/NOT       │   • Kill, Gather, Explore objectives      │ │ │
│  │  │  • 20+ built-in conditions     │   • Progress tracking                     │ │ │
│  │  │  • YAML/JSON serialization     │   • Event-driven updates                  │ │ │
│  │  └────────────────────────────────┴───────────────────────────────────────────┘ │ │
│  │                                          │                                        │ │
│  │  ┌───────────────────────────────────────┴───────────────────────────────────┐   │ │
│  │  │                      SF-02: Core Library                                  │   │ │
│  │  │  WeightedSelector │ RateLimiter │ ProgressTracker │ ConfigSerializer      │   │ │
│  │  │  ExecutionTrace │ Result<T> │ Validators                                  │   │ │
│  │  └───────────────────────────────────────────────────────────────────────────┘   │ │
│  │                                          │                                        │ │
│  │  ┌───────────────────────────────────────┴───────────────────────────────────┐   │ │
│  │  │                      SF-01: Accessor API                                  │   │ │
│  │  │  ╔═════════════════════════════════════════════════════════════════════╗ │   │ │
│  │  │  ║  PlayerAccessor │ ItemAccessor │ WorldAccessor │ EventAccessor      ║ │   │ │
│  │  │  ║  InventoryAccessor │ SchedulerAccessor │ StorageAccessor │ UIAccessor║ │   │ │
│  │  │  ║                                                                      ║ │   │ │
│  │  │  ║  LocationData │ PlayerData │ ItemData │ EventData (DTOs)            ║ │   │ │
│  │  │  ╚═════════════════════════════════════════════════════════════════════╝ │   │ │
│  │  └───────────────────────────────────────────────────────────────────────────┘   │ │
│  │                                                                                   │ │
│  └───────────────────────────────────────────────────────────────────────────────────┘ │
│                                             │                                           │
│                                             │ implemented by                            │
│                                             ▼                                           │
│  ┌───────────────────────────────────────────────────────────────────────────────────┐ │
│  │                         STANDALONE ADAPTER                                        │ │
│  │                       ** ONLY HYTALE IMPORTS HERE **                              │ │
│  ├───────────────────────────────────────────────────────────────────────────────────┤ │
│  │                                                                                   │ │
│  │  ┌─────────────────────────────────────────────────────────────────────────────┐ │ │
│  │  │                      SA-01: Hytale Adapter                                  │ │ │
│  │  │                                                                             │ │ │
│  │  │  HytalePlayerAccessor │ HytaleItemAccessor │ HytaleWorldAccessor           │ │ │
│  │  │  HytaleEventAccessor │ HytaleSchedulerAccessor │ HytaleStorageAccessor     │ │ │
│  │  │                                                                             │ │ │
│  │  │  import com.hytale.api.Server;                                              │ │ │
│  │  │  import com.hytale.api.entity.Player;                                       │ │ │
│  │  │  import com.hytale.api.world.World;                                         │ │ │
│  │  │  ... (ONLY place with Hytale imports)                                       │ │ │
│  │  └─────────────────────────────────────────────────────────────────────────────┘ │ │
│  │                                                                                   │ │
│  │  ┌─────────────────────────────────────────────────────────────────────────────┐ │ │
│  │  │                      SA-02: Mock Adapter (Testing)                          │ │ │
│  │  │                                                                             │ │ │
│  │  │  InMemoryPlayerAccessor │ InMemoryItemAccessor │ etc.                       │ │ │
│  │  │  (For unit tests without game engine)                                       │ │ │
│  │  └─────────────────────────────────────────────────────────────────────────────┘ │ │
│  │                                                                                   │ │
│  └───────────────────────────────────────────────────────────────────────────────────┘ │
│                                             │                                           │
└─────────────────────────────────────────────┼───────────────────────────────────────────┘
                                              │ calls
                                              ▼
┌───────────────────────────────────────────────────────────────────────────────────────┐
│                                  EXTERNAL SYSTEMS                                     │
├───────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                       │
│  ┌─────────────────────────────────┐      ┌─────────────────────────────────────────┐│
│  │     Hytale Game Engine API      │      │           Database Server               ││
│  │     (Alpha - Subject to Change) │      │        (SQLite/MySQL/PostgreSQL)        ││
│  │                                 │      │                                         ││
│  │  • Entity System               │      │  • Player data                          ││
│  │  • World Management            │      │  • Quest progress                       ││
│  │  • Event Dispatch              │      │  • Inventory state                      ││
│  │  • UI Rendering                │      │  • Guild information                    ││
│  │  • Networking                  │      │  • Economy transactions                 ││
│  └─────────────────────────────────┘      └─────────────────────────────────────────┘│
│                                                                                       │
└───────────────────────────────────────────────────────────────────────────────────────┘
```

---

## Container Inventory

### LOTR Core (Full Experience)

| Attribute | Value |
|-----------|-------|
| **Type** | Java Server-side Mod |
| **Purpose** | Complete Lord of the Rings gameplay experience |
| **Technology** | Java 17+, Hytale Modding API (via Adapter) |
| **Responsibilities** | World generation, combat, factions, guilds, NPCs, quests |

### Standalone Mods

| Container | Purpose | Dependencies | Hytale Imports |
|-----------|---------|--------------|----------------|
| **Quest Book Lite** | Quest journal and tracking | SF-03, SF-04, SF-02, SF-01 | ❌ None |
| **Quest Tracker UI** | HUD overlay for objectives | SF-04, SF-02, SF-01 | ❌ None |
| **Dynamic Quest Generator** | Procedural quest creation | SF-03, SF-02, SF-01 | ❌ None |
| **Loot Table Engine** | Weighted random loot | SF-03, SF-02, SF-01 | ❌ None |
| **PoE Item System** | Affixes, sockets, crafting | SF-02, SF-01 | ❌ None |
| **Passive Skill Tree** | 1000+ interconnected nodes | SF-02, SF-01 | ❌ None |
| **Skill Gem System** | Socketable skills with supports | PoE Items, SF-01 | ❌ None |
| **Work System** | Jobs, professions, gathering | SF-03, SF-02, SF-01 | ❌ None |
| **Quest Reward Balancer** | Dynamic reward scaling | SF-02, SF-01 | ❌ None |

### Standalone Framework

| Container | Purpose | Dependencies | Hytale Imports |
|-----------|---------|--------------|----------------|
| **SF-01: Accessor API** | Platform-agnostic interfaces | None | ❌ None |
| **SF-02: Core Library** | Common utilities | SF-01 | ❌ None |
| **SF-03: Condition Framework** | Composable conditions | SF-02, SF-01 | ❌ None |
| **SF-04: Objective Tracking** | Goal progress tracking | SF-03, SF-02, SF-01 | ❌ None |

### Standalone Adapter

| Container | Purpose | Dependencies | Hytale Imports |
|-----------|---------|--------------|----------------|
| **SA-01: Hytale Adapter** | Implements SF-01 for Hytale | SF-01, Hytale API | ✅ **Yes** |
| **SA-02: Mock Adapter** | Testing implementation | SF-01 | ❌ None |

---

## Dependency Rules

```
╔═══════════════════════════════════════════════════════════════════════════════╗
║                         ARCHITECTURAL CONSTRAINTS                             ║
╠═══════════════════════════════════════════════════════════════════════════════╣
║                                                                               ║
║  ✅ ALLOWED:                                                                  ║
║     • Mods → Framework (SM-* depends on SF-*)                                ║
║     • Framework → Accessor API (SF-03/04 depends on SF-02 depends on SF-01) ║
║     • Adapter → Accessor API (SA-01 implements SF-01)                        ║
║     • Adapter → Hytale API (SA-01 calls Hytale)                              ║
║                                                                               ║
║  ❌ FORBIDDEN:                                                                ║
║     • Mods → Hytale API (No direct imports)                                  ║
║     • Framework → Hytale API (No direct imports)                             ║
║     • Framework → Adapter (No reverse dependency)                             ║
║     • Mods → Adapter (No direct dependency)                                   ║
║                                                                               ║
╚═══════════════════════════════════════════════════════════════════════════════╝
```

---

## Runtime Initialization

At server startup, the adapter is registered with the framework:

```java
// In Hytale Adapter mod initialization
public class HytaleAdapterPlugin {
    
    public void onEnable(Server server) {
        // Create the Hytale-specific adapter provider
        AccessorProvider provider = new HytaleAdapterProvider(server);
        
        // Register with the accessor registry
        AccessorRegistry.setProvider(provider);
        
        // Now all standalone mods can use:
        // AccessorRegistry.getProvider().getPlayerAccessor()
        // without knowing about Hytale
    }
}
```

---

## Related Diagrams

- [C1: System Context](C1-system-context.md) - Zooms out to show external actors
- [C3: Component Diagram](C3-component.md) - Zooms into container internals

---

## Related Documents

- [[../../00-Argonath-Specifications/00-Architecture/00-index|Architecture Index]]
- [[standalone-framework/SF-00-index|Standalone Framework Index]]
- [[standalone-adapter/SA-00-index|Standalone Adapter Index]]
- [[standalone-mods/SM-00-index|Standalone Mods Index]]
