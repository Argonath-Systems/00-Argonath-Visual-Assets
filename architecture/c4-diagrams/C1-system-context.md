---
id: c1-system-context
title: "C1: System Context Diagram"
tags:
  - architecture
  - c4
  - context
  - level1
created: 2026-01-17
updated: 2026-01-17
---

# C1: System Context Diagram

> [!abstract] Overview
> The System Context diagram shows the **Argonath Systems** system as a whole and its relationships with external actors and systems. This is the highest level of abstraction in the C4 model.

---

## System Context Diagram

```mermaid
C4Context
    title System Context Diagram - Argonath Systems

    Person(player, "Player", "A user playing on a LOTR-themed Hytale server")
    Person(modder, "Mod Developer", "Developer creating mods using LOTR libraries")
    Person(admin, "Server Administrator", "Manages and configures the game server")
    Person(creator, "Content Creator", "Creates quests, items, and world content")

    System(lotr, "Argonath Systems", "Comprehensive LOTR-themed modded experience for Hytale with reusable standalone mods")

    System_Ext(hytale, "Hytale Game Engine", "The game platform providing core gameplay, rendering, and networking")
    System_Ext(curseforge, "CurseForge", "Mod distribution and monetization platform")
    System_Ext(database, "Database Server", "Persistent data storage (SQLite/MySQL/PostgreSQL)")
    System_Ext(tts, "TTS Service", "Text-to-Speech service for NPC dialogue")

    Rel(player, lotr, "Plays on", "Game Client")
    Rel(admin, lotr, "Configures & manages", "Config Files / Admin UI")
    Rel(modder, lotr, "Uses libraries from", "Maven/Gradle")
    Rel(creator, lotr, "Creates content for", "YAML/JSON")

    Rel(lotr, hytale, "Runs on", "Hytale Modding API")
    Rel(lotr, database, "Persists data to", "JDBC")
    Rel(lotr, tts, "Generates speech via", "HTTP/gRPC")
    Rel(lotr, curseforge, "Distributed via", "HTTP")
    
    Rel(modder, curseforge, "Downloads mods from", "HTTP")
```

---

## Text-Based Diagram

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                              EXTERNAL ACTORS                                │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   ┌──────────┐   ┌─────────────┐   ┌───────────────┐   ┌───────────────┐  │
│   │  Player  │   │ Mod Developer│   │ Server Admin  │   │Content Creator│  │
│   │          │   │             │   │               │   │               │  │
│   │ Plays on │   │Uses libs    │   │Configures     │   │Creates quests │  │
│   │ server   │   │for own mods │   │& manages      │   │items, content │  │
│   └────┬─────┘   └──────┬──────┘   └───────┬───────┘   └───────┬───────┘  │
│        │                │                  │                   │          │
└────────┼────────────────┼──────────────────┼───────────────────┼──────────┘
         │                │                  │                   │
         ▼                ▼                  ▼                   ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                                                                             │
│                        ╔═══════════════════════════════════╗                │
│                        ║                                   ║                │
│                        ║      ARGONATH SYSTEMS            ║                │
│                        ║                                   ║                │
│                        ║   • Comprehensive LOTR Experience ║                │
│                        ║   • Reusable Standalone Mods      ║                │
│                        ║   • Platform-Agnostic Libraries   ║                │
│                        ║                                   ║                │
│                        ╚═══════════════════════════════════╝                │
│                                       │                                     │
└───────────────────────────────────────┼─────────────────────────────────────┘
                                        │
         ┌──────────────────────────────┼──────────────────────────────┐
         │                              │                              │
         ▼                              ▼                              ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                              EXTERNAL SYSTEMS                               │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   ┌───────────────────┐   ┌────────────────┐   ┌─────────────────────────┐ │
│   │                   │   │                │   │                         │ │
│   │  Hytale Engine    │   │   Database     │   │      CurseForge         │ │
│   │  (Game Platform)  │   │   Server       │   │   (Mod Distribution)    │ │
│   │                   │   │                │   │                         │ │
│   │  • Rendering      │   │  • SQLite      │   │  • Mod hosting          │ │
│   │  • Networking     │   │  • MySQL       │   │  • CurseForge Points    │ │
│   │  • Physics        │   │  • PostgreSQL  │   │  • Community            │ │
│   │  • Modding API    │   │                │   │                         │ │
│   └───────────────────┘   └────────────────┘   └─────────────────────────┘ │
│                                                                             │
│   ┌───────────────────┐                                                     │
│   │                   │                                                     │
│   │   TTS Service     │                                                     │
│   │   (Optional)      │                                                     │
│   │                   │                                                     │
│   └───────────────────┘                                                     │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## Actors

### Players

| Actor | Description | Interactions |
|-------|-------------|--------------|
| **Player** | End user playing on a LOTR-themed Hytale server | Connects via game client, experiences all gameplay features |
| **Server Administrator** | Technical operator who manages the server | Configures mods, manages permissions, monitors performance |
| **Content Creator** | Designer who creates quests, items, NPCs | Uses YAML/JSON to define game content |
| **Mod Developer** | Developer who uses LOTR libraries in their own mods | Imports Maven/Gradle dependencies, uses public APIs |

---

## External Systems

### Hytale Game Engine
- **Type**: Game Platform
- **Relationship**: Argonath Systems runs as mods on Hytale
- **Protocol**: Hytale Modding API (Java-based)
- **Criticality**: Essential - cannot function without it
- **Risk**: API is Alpha/Pre-release - will change significantly

> [!warning] Platform Dependency
> Hytale is the only external system that poses architectural risk. All Hytale API calls are isolated in the `standalone-adapter/` layer to minimize impact of API changes.

### Database Server
- **Type**: Data persistence
- **Relationship**: Stores all persistent game data
- **Protocol**: JDBC
- **Options**: SQLite (default), MySQL, PostgreSQL
- **Criticality**: High - required for gameplay state

### CurseForge
- **Type**: Distribution platform
- **Relationship**: Hosts standalone mods for download
- **Protocol**: HTTP (CurseForge API)
- **Criticality**: Medium - affects monetization and distribution
- **Monetization**: CurseForge Points for downloads

### TTS Service (Optional)
- **Type**: External API
- **Relationship**: Generates speech audio for NPC dialogue
- **Protocol**: HTTP/gRPC
- **Criticality**: Low - optional enhancement

---

## Scope Definition

### In Scope
- All Argonath Systems game systems
- All standalone framework libraries
- All standalone mods for CurseForge
- Platform abstraction layer
- Hytale adapter implementation

### Out of Scope
- Hytale game engine internals
- CurseForge platform internals
- Database server internals
- Third-party TTS services

---

## Key Boundaries

```
┌────────────────────────────────────────────────────────────────────┐
│                   SYSTEM BOUNDARY                                  │
│                                                                    │
│    ┌────────────────────────────────────────────────────────────┐ │
│    │                TRUST BOUNDARY                              │ │
│    │                                                            │ │
│    │    Business Logic (Zero Hytale Imports)                    │ │
│    │                                                            │ │
│    └────────────────────────────────────────────────────────────┘ │
│                              │                                     │
│                              ▼                                     │
│    ┌────────────────────────────────────────────────────────────┐ │
│    │              PLATFORM BOUNDARY                             │ │
│    │                                                            │ │
│    │    Accessor Interfaces (Abstraction Layer)                 │ │
│    │                                                            │ │
│    └────────────────────────────────────────────────────────────┘ │
│                              │                                     │
└──────────────────────────────┼─────────────────────────────────────┘
                               │
                               ▼
               ┌───────────────────────────────────┐
               │        EXTERNAL BOUNDARY          │
               │                                   │
               │    Hytale API (Alpha - Volatile)  │
               │                                   │
               └───────────────────────────────────┘
```

---

## Related Diagrams

- [C2: Container Diagram](C2-container.md) - Zooms into Argonath Systems system
- [C3: Component Diagram](C3-component.md) - Zooms into individual containers

---

## Related Documents

- [[../../00-Argonath-Specifications/00-Architecture/00-index|Architecture Index]]
- [[../../00-Argonath-Specifications/00-Architecture/SF-01-accessor-api|Platform Abstraction & Accessor API]]
