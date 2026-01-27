---
id: c4-index
title: C4 Architecture Documentation
tags:
  - architecture
  - c4
  - diagrams
  - design
created: 2026-01-17
updated: 2026-01-17
---

# C4 Architecture Documentation

> [!abstract] Overview
> This folder contains C4 model diagrams for the **Argonath Systems** project. The C4 model provides a hierarchical way to visualize software architecture at different levels of abstraction.

## C4 Model Levels

| Level | Name | Description | Document |
|-------|------|-------------|----------|
| **C1** | System Context | Shows the system and its relationships with users and external systems | [C1-system-context.md](C1-system-context.md) |
| **C2** | Container | Shows the high-level technical building blocks (applications, databases) | [C2-container.md](C2-container.md) |
| **C3** | Component | Shows the internal structure of containers | [C3-component.md](C3-component.md) |
| **C4** | Code | Shows the implementation details (classes, interfaces) | (Defer to code/specs) |

---

## Key Architecture Principles

### Platform Abstraction (Critical)

```
╔═══════════════════════════════════════════════════════════════════════╗
║                    ZERO HYTALE IMPORTS RULE                           ║
╠═══════════════════════════════════════════════════════════════════════╣
║  • All business logic is platform-agnostic                           ║
║  • Game engine interactions go through Accessor interfaces            ║
║  • Only standalone-adapter/ contains Hytale API imports              ║
║  • Enables testing without game engine                                ║
║  • Protects against Hytale Alpha API changes                         ║
╚═══════════════════════════════════════════════════════════════════════╝
```

### Dependency Flow

```
Argonath Systems (Full Experience)
         │
         ▼
Standalone Mods (Quest Book, Loot, PoE Systems)
         │
         ▼
Standalone Framework (Accessor API, Core Lib, Conditions)
         │
         ▼ implemented by
Standalone Adapter (Hytale Adapter)
         │
         ▼
Hytale Game Engine API
```

---

## Diagram Notation

All diagrams use **Mermaid** syntax for compatibility with GitHub, GitLab, Obsidian, and other Markdown renderers.

### Color Coding

| Color | Meaning |
|-------|---------|
| 🟦 Blue | External systems/actors |
| 🟩 Green | Internal systems/containers (platform-agnostic) |
| 🟧 Orange | Platform adapter layer (Hytale-specific) |
| 🟥 Red | External game engine (Hytale API) |
| 🟪 Purple | Standalone mods for CurseForge |

---

## Quick Navigation

- [C1: System Context](C1-system-context.md) - Who uses the system?
- [C2: Container](C2-container.md) - What are the major deployable units?
- [C3: Component](C3-component.md) - What's inside each container?

---

## Related Documents

- [[../../00-Argonath-Specifications/00-Architecture/00-index|Architecture Index]]
- [[../../00-Argonath-Specifications/00-Architecture/SF-01-accessor-api|Platform Abstraction & Accessor API]]
- [[standalone-framework/SF-00-index|Standalone Framework Index]]
- [[standalone-adapter/SA-00-index|Standalone Adapter Index]]
- [[standalone-mods/SM-00-index|Standalone Mods Index]]

### Design Validation

| Document | Purpose |
|----------|---------|
| [CHALLENGE: Accessor API vs Hytale](../CHALLENGE-accessor-api-vs-hytale.md) | Validation of design against actual Hytale modding API documentation |
