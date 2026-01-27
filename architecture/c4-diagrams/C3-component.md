---
id: c3-component
title: "C3: Component Diagrams"
tags:
  - architecture
  - c4
  - component
  - level3
created: 2026-01-17
updated: 2026-01-17
---

# C3: Component Diagrams

> [!abstract] Overview
> The Component diagrams show the internal structure of each container. This document covers the key containers: Accessor API, Core Library, Condition Framework, Objective Tracking, Hytale Adapter, and representative Standalone Mods.

---

## 1. SF-01: Accessor API Components

> [!tip] Key Container
> The Accessor API is the foundation of the entire architecture. It defines all interfaces that abstract Hytale API interactions.

```mermaid
C4Component
    title Component Diagram - SF-01: Accessor API

    Container_Boundary(sf01, "SF-01: Accessor API") {
        Component(provider, "AccessorProvider", "Interface", "Central provider for all accessor instances")
        
        Component(player, "PlayerAccessor", "Interface", "Player operations: level, health, location, permissions")
        Component(entity, "EntityAccessor", "Interface", "Entity CRUD: spawn, query, components")
        Component(item, "ItemAccessor", "Interface", "Item definitions and creation")
        Component(inventory, "InventoryAccessor", "Interface", "Inventory queries and modifications")
        Component(world, "WorldAccessor", "Interface", "World/biome/zone queries")
        Component(event, "EventAccessor", "Interface", "Event registration and emission")
        Component(scheduler, "SchedulerAccessor", "Interface", "Task scheduling")
        Component(storage, "StorageAccessor", "Interface", "Persistent data storage")
        Component(ui, "UIAccessor", "Interface", "UI rendering operations")
        
        Component(dtos, "Data Transfer Objects", "Records", "PlayerData, LocationData, ItemData, EventData")
    }

    Rel(provider, player, "provides")
    Rel(provider, entity, "provides")
    Rel(provider, item, "provides")
    Rel(provider, inventory, "provides")
    Rel(provider, world, "provides")
    Rel(provider, event, "provides")
    Rel(provider, scheduler, "provides")
    Rel(provider, storage, "provides")
    Rel(provider, ui, "provides")
    
    Rel(player, dtos, "uses")
    Rel(entity, dtos, "uses")
    Rel(item, dtos, "uses")
    Rel(inventory, dtos, "uses")
    Rel(world, dtos, "uses")
    Rel(event, dtos, "uses")
```

### Text Diagram

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                         SF-01: ACCESSOR API                                     │
│                         ** ZERO HYTALE IMPORTS **                               │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│  ┌─────────────────────────────────────────────────────────────────────────┐   │
│  │                      AccessorProvider (Interface)                       │   │
│  │                                                                         │   │
│  │  + getPlayerAccessor(): PlayerAccessor                                  │   │
│  │  + getEntityAccessor(): EntityAccessor                                  │   │
│  │  + getItemAccessor(): ItemAccessor                                      │   │
│  │  + getInventoryAccessor(): InventoryAccessor                            │   │
│  │  + getWorldAccessor(): WorldAccessor                                    │   │
│  │  + getEventAccessor(): EventAccessor                                    │   │
│  │  + getSchedulerAccessor(): SchedulerAccessor                            │   │
│  │  + getStorageAccessor(): StorageAccessor                                │   │
│  │  + getUIAccessor(): UIAccessor                                          │   │
│  │  + getSoundAccessor(): SoundAccessor           [NEW]                    │   │
│  │  + getNotificationAccessor(): NotificationAccessor  [NEW]               │   │
│  │  + getHologramAccessor(): HologramAccessor     [NEW]                    │   │
│  │  + getWorldExecutor(): WorldExecutor           [NEW - Thread Safety]    │   │
│  │  + getPlatformId(): String                                              │   │
│  │  + supports(Capability): boolean                                        │   │
│  └─────────────────────────────────────────────────────────────────────────┘   │
│                                      │                                          │
│        ┌─────────────────┬───────────┼───────────┬─────────────────┐           │
│        ▼                 ▼           ▼           ▼                 ▼           │
│  ┌───────────┐   ┌───────────┐ ┌───────────┐ ┌───────────┐ ┌───────────┐       │
│  │  Player   │   │  Entity   │ │   Item    │ │ Inventory │ │   World   │       │
│  │  Accessor │   │  Accessor │ │  Accessor │ │  Accessor │ │  Accessor │       │
│  ├───────────┤   ├───────────┤ ├───────────┤ ├───────────┤ ├───────────┤       │
│  │getPlayer()│   │getEntity()│ │getItemDef│ │getItems() │ │getBiome() │       │
│  │getLevel() │   │spawn()    │ │createItem│ │hasItem()  │ │getZone()  │       │
│  │teleport() │   │damage()   │ │getTags() │ │addItem()  │ │getTime()  │       │
│  │getHealth()│   │component()│ │getStats()│ │remove()   │ │getWeather│       │
│  └───────────┘   └───────────┘ └───────────┘ └───────────┘ └───────────┘       │
│                                                                                 │
│  ┌───────────┐   ┌───────────┐ ┌───────────┐ ┌───────────┐ ┌───────────┐       │
│  │   Event   │   │ Scheduler │ │  Storage  │ │   Sound   │ │  Notify   │  NEW  │
│  │  Accessor │   │  Accessor │ │  Accessor │ │  Accessor │ │  Accessor │       │
│  ├───────────┤   ├───────────┤ ├───────────┤ ├───────────┤ ├───────────┤       │
│  │register() │   │runLater() │ │save()     │ │playSound()│ │sendNotif()│       │
│  │emit()     │   │runTimer() │ │load()     │ │playSnd3D()│ │            │       │
│  │translate()│   │cancel()   │ │delete()   │ │soundExists│ │            │       │
│  └───────────┘   └───────────┘ └───────────┘ └───────────┘ └───────────┘       │
│                                                                                 │
│  ┌───────────┐   ┌─────────────────────────────────────────────────────────┐   │
│  │ Hologram  │   │                   WorldExecutor [NEW]                   │   │
│  │  Accessor │   │  executeSync(Runnable) - Block until world thread runs  │   │
│  ├───────────┤   │  executeAsync(Runnable) - Fire and forget               │   │
│  │create()   │   │  isWorldThread() - Check current thread                 │   │
│  │update()   │   │  executeSmart() - Auto-detect thread                    │   │
│  │remove()   │   └─────────────────────────────────────────────────────────┘   │
│  └───────────┘                                                                  │
│                                                                                 │
│  ┌─────────────────────────────────────────────────────────────────────────┐   │
│  │                    Data Transfer Objects (Records)                      │   │
│  │                                                                         │   │
│  │  PlayerData     │ LocationData    │ ItemData       │ EventData         │   │
│  │  ────────────   │ ──────────────  │ ──────────     │ ─────────         │   │
│  │  UUID id        │ String worldId  │ String itemId  │ String eventType  │   │
│  │  String name    │ double x,y,z    │ int count      │ UUID playerId     │   │
│  │  int level      │ float yaw,pitch │ double durab.  │ Map<> data        │   │
│  │  double health  │                 │ Map<> metadata │ Instant timestamp │   │
│  │                                                                         │   │
│  │  NotificationData │ SoundCategory  │ HologramData  │ MessageData       │   │
│  └─────────────────────────────────────────────────────────────────────────┘   │
│                                                                                 │
└─────────────────────────────────────────────────────────────────────────────────┘
```

### Component Details

| Component | Type | Responsibility |
|-----------|------|----------------|
| `AccessorProvider` | Interface | Factory for all accessor instances |
| `PlayerAccessor` | Interface | All player-related operations |
| `EntityAccessor` | Interface | Entity lifecycle and component access |
| `ItemAccessor` | Interface | Item definition and creation |
| `InventoryAccessor` | Interface | Inventory queries and modifications |
| `WorldAccessor` | Interface | World state queries |
| `EventAccessor` | Interface | Event registration and emission |
| `SchedulerAccessor` | Interface | Task scheduling and timers |
| `StorageAccessor` | Interface | Persistent data operations |
| `UIAccessor` | Interface | UI rendering and interactions |
| `SoundAccessor` | Interface | **NEW** - 3D positioned sound playback |
| `NotificationAccessor` | Interface | **NEW** - Toast notifications |
| `HologramAccessor` | Interface | **NEW** - Floating text management |
| `WorldExecutor` | Interface | **NEW** - Thread-safe ECS execution |
| `Data Transfer Objects` | Records | Platform-agnostic data containers |

---

## 3. SF-05: Stats Library Components

```mermaid
C4Component
    title Component Diagram - SF-05: Stats Library

    Container_Boundary(sf05, "SF-05: Stats Library") {
        Component(stat_container, "StatContainer", "Class", "Holds stats for an entity/item")
        Component(stat_def, "StatDefinition", "Class", "Metadata about a stat (name, min/max, tags)")
        Component(modifier, "StatModifier", "Class", "Value modification (+10, +10%)")
        Component(formula, "Formula", "Interface", "Complex calculation logic")
        Component(sync, "StatSyncer", "Class", "Syncs stats to client/UI")
    }

    Rel(stat_container, stat_def, "Uses")
    Rel(stat_container, modifier, "Applies")
    Rel(modifier, formula, "Uses")
```

### Text Diagram

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                         SF-05: STATS LIBRARY                                    │
│                         ** ZERO HYTALE IMPORTS **                               │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│  ┌─────────────────────────┐       ┌──────────────────────────────────────┐     │
│  │     StatContainer       │◄──────│          StatModifier                │     │
│  │                         │       │                                      │     │
│  │ - stats: Map<String, V> │       │ - type: FLAT | PERCENT_ADD | MORE    │     │
│  │ - modifiers: List<Mod>  │       │ - value: double                      │     │
│  │                         │       │ - source: String (e.g. "Item X")     │     │
│  │ + getStat(name)         │       │ - condition: Condition               │     │
│  │ + addModifier(mod)      │       └──────────────────────────────────────┘     │
│  │ + recalculate()         │                                                    │
│  └───────────┬─────────────┘                                                    │
│              │                                                                  │
│              ▼                                                                  │
│  ┌─────────────────────────┐                                                    │
│  │    StatDefinition       │                                                    │
│  │                         │                                                    │
│  │ - id: String            │                                                    │
│  │ - defaultValue: double  │                                                    │
│  │ - tags: Set<String>     │                                                    │
│  │ - min/max: double       │                                                    │
│  └─────────────────────────┘                                                    │
│                                                                                 │
└─────────────────────────────────────────────────────────────────────────────────┘
```

## 4. SF-02: Core Library Components

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                         SF-02: CORE LIBRARY                                     │
│                         ** ZERO HYTALE IMPORTS **                               │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│  ┌─────────────────────────────────────────────────────────────────────────┐   │
│  │                        core.random                                      │   │
│  │                                                                         │   │
│  │  ┌─────────────────────────┐  ┌──────────────────────────────────────┐ │   │
│  │  │   WeightedSelector<T>   │  │   WeightedEntry<T>                   │ │   │
│  │  │   (Interface)           │  │   (Record)                           │ │   │
│  │  │                         │  │                                      │ │   │
│  │  │  + selectOne()          │  │   item: T                            │ │   │
│  │  │  + selectMultiple()     │  │   weight: double                     │ │   │
│  │  │  + selectOneWhere()     │  │                                      │ │   │
│  │  └─────────────────────────┘  └──────────────────────────────────────┘ │   │
│  │  ┌─────────────────────────┐                                           │   │
│  │  │ DefaultWeightedSelector │                                           │   │
│  │  │ (Implementation)        │                                           │   │
│  │  └─────────────────────────┘                                           │   │
│  └─────────────────────────────────────────────────────────────────────────┘   │
│                                                                                 │
│  ┌─────────────────────────────────────────────────────────────────────────┐   │
│  │                        core.ratelimit                                   │   │
│  │                                                                         │   │
│  │  ┌─────────────────────────┐  ┌──────────────────────────────────────┐ │   │
│  │  │   RateLimiter<K>        │  │   RateLimitConfig                    │ │   │
│  │  │   (Interface)           │  │   (Record)                           │ │   │
│  │  │                         │  │                                      │ │   │
│  │  │  + checkLimit()         │  │   burstLimit: int                    │ │   │
│  │  │  + recordAction()       │  │   burstWindow: Duration              │ │   │
│  │  │  + reset()              │  │   hourlyLimit: int                   │ │   │
│  │  │  + getRemainingTime()   │  │   dailyLimit: int                    │ │   │
│  │  └─────────────────────────┘  └──────────────────────────────────────┘ │   │
│  │  ┌─────────────────────────┐  ┌──────────────────────────────────────┐ │   │
│  │  │ InMemoryRateLimiter     │  │   RateLimitResult                    │ │   │
│  │  │ (Implementation)        │  │   (Record)                           │ │   │
│  │  └─────────────────────────┘  └──────────────────────────────────────┘ │   │
│  └─────────────────────────────────────────────────────────────────────────┘   │
│                                                                                 │
│  ┌─────────────────────────────────────────────────────────────────────────┐   │
│  │                        core.progress                                    │   │
│  │                                                                         │   │
│  │  ┌─────────────────────────┐  ┌──────────────────────────────────────┐ │   │
│  │  │   ProgressTracker       │  │   ProgressState                      │ │   │
│  │  │   (Interface)           │  │   (Record)                           │ │   │
│  │  │                         │  │                                      │ │   │
│  │  │  + getCurrentProgress() │  │   current: int                       │ │   │
│  │  │  + getRequiredProgress()│  │   required: int                      │ │   │
│  │  │  + getPercentage()      │  │   percentage: float                  │ │   │
│  │  │  + isComplete()         │  │   complete: boolean                  │ │   │
│  │  │  + increment()          │  │   completedAt: Instant               │ │   │
│  │  └─────────────────────────┘  └──────────────────────────────────────┘ │   │
│  └─────────────────────────────────────────────────────────────────────────┘   │
│                                                                                 │
│  ┌─────────────────────────────────────────────────────────────────────────┐   │
│  │                        core.config                                      │   │
│  │                                                                         │   │
│  │  ┌─────────────────────────┐  ┌──────────────────────────────────────┐ │   │
│  │  │   ConfigSerializer<T>   │  │   ConfigRegistry                     │ │   │
│  │  │   (Interface)           │  │   (Class)                            │ │   │
│  │  │                         │  │                                      │ │   │
│  │  │  + deserialize()        │  │  + register()                        │ │   │
│  │  │  + serialize()          │  │  + getSerializer()                   │ │   │
│  │  │  + validate()           │  │  + deserialize()                     │ │   │
│  │  └─────────────────────────┘  └──────────────────────────────────────┘ │   │
│  └─────────────────────────────────────────────────────────────────────────┘   │
│                                                                                 │
│  ┌─────────────────────────────────────────────────────────────────────────┐   │
│  │                        core.result                                      │   │
│  │                                                                         │   │
│  │  ┌─────────────────────────────────────────────────────────────────┐   │   │
│  │  │   Result<T, E>   (Sealed Interface)                             │   │   │
│  │  │                                                                 │   │   │
│  │  │   + isSuccess(): boolean        + Success<T> (record)           │   │   │
│  │  │   + isFailure(): boolean        + Failure<E> (record)           │   │   │
│  │  │   + map(): Result               + of(): static factory          │   │   │
│  │  │   + flatMap(): Result           + error(): static factory       │   │   │
│  │  └─────────────────────────────────────────────────────────────────┘   │   │
│  └─────────────────────────────────────────────────────────────────────────┘   │
│                                                                                 │
│  ┌─────────────────────────────────────────────────────────────────────────┐   │
│  │                        core.debug                                       │   │
│  │                                                                         │   │
│  │  ┌─────────────────────────┐  ┌──────────────────────────────────────┐ │   │
│  │  │   ExecutionTrace        │  │   TraceEntry                         │ │   │
│  │  │   (Interface)           │  │   (Record)                           │ │   │
│  │  │                         │  │                                      │ │   │
│  │  │  + startOperation()     │  │   operationName: String              │ │   │
│  │  │  + endOperation()       │  │   startTime: Instant                 │ │   │
│  │  │  + addChild()           │  │   endTime: Instant                   │ │   │
│  │  │  + setResult()          │  │   success: boolean                   │ │   │
│  │  │  + toPrettyString()     │  │   result: Object                     │ │   │
│  │  └─────────────────────────┘  └──────────────────────────────────────┘ │   │
│  └─────────────────────────────────────────────────────────────────────────┘   │
│                                                                                 │
└─────────────────────────────────────────────────────────────────────────────────┘
```

---

## 3. SF-03: Condition Framework Components

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                      SF-03: CONDITION FRAMEWORK                                 │
│                         ** ZERO HYTALE IMPORTS **                               │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│  ┌─────────────────────────────────────────────────────────────────────────┐   │
│  │                          Core Interfaces                                │   │
│  │                                                                         │   │
│  │  ┌────────────────────────────────────────────────────────────────┐    │   │
│  │  │   Condition<C extends ConditionContext>  (Interface)           │    │   │
│  │  │                                                                │    │   │
│  │  │   + evaluate(context): boolean                                 │    │   │
│  │  │   + getDescription(): String                                   │    │   │
│  │  │   + getType(): String                                          │    │   │
│  │  │   + and(other): Condition<C>                                   │    │   │
│  │  │   + or(other): Condition<C>                                    │    │   │
│  │  │   + not(): Condition<C>                                        │    │   │
│  │  └────────────────────────────────────────────────────────────────┘    │   │
│  │                                                                         │   │
│  │  ┌────────────────────────────────────────────────────────────────┐    │   │
│  │  │   ConditionContext  (Interface)                                │    │   │
│  │  │                                                                │    │   │
│  │  │   + getPlayerId(): UUID                                        │    │   │
│  │  │   + getTimestamp(): Instant                                    │    │   │
│  │  │   + getData(key, type): Optional<T>                            │    │   │
│  │  └────────────────────────────────────────────────────────────────┘    │   │
│  └─────────────────────────────────────────────────────────────────────────┘   │
│                                                                                 │
│  ┌─────────────────────────────────────────────────────────────────────────┐   │
│  │                       Composition Conditions                            │   │
│  │                                                                         │   │
│  │  ┌───────────────┐  ┌───────────────┐  ┌───────────────┐               │   │
│  │  │ AndCondition  │  │ OrCondition   │  │ NotCondition  │               │   │
│  │  │               │  │               │  │               │               │   │
│  │  │ All must pass │  │ Any must pass │  │ Inverts result│               │   │
│  │  └───────────────┘  └───────────────┘  └───────────────┘               │   │
│  │                                                                         │   │
│  │  ┌───────────────┐  ┌───────────────┐                                  │   │
│  │  │ AllCondition  │  │ AnyCondition  │                                  │   │
│  │  │               │  │               │                                  │   │
│  │  │ List version  │  │ List version  │                                  │   │
│  │  └───────────────┘  └───────────────┘                                  │   │
│  └─────────────────────────────────────────────────────────────────────────┘   │
│                                                                                 │
│  ┌─────────────────────────────────────────────────────────────────────────┐   │
│  │                       Built-in Conditions (20+)                         │   │
│  │                                                                         │   │
│  │  ┌─────────────────────────────────────────────────────────────────┐   │   │
│  │  │  PLAYER CONDITIONS                                              │   │   │
│  │  │  HasLevel │ HasPermission │ HasPlaytime │ IsInGroup             │   │   │
│  │  └─────────────────────────────────────────────────────────────────┘   │   │
│  │                                                                         │   │
│  │  ┌─────────────────────────────────────────────────────────────────┐   │   │
│  │  │  INVENTORY CONDITIONS                                           │   │   │
│  │  │  HasItem │ HasItemTag │ HasEmptySlots │ HasCurrency             │   │   │
│  │  └─────────────────────────────────────────────────────────────────┘   │   │
│  │                                                                         │   │
│  │  ┌─────────────────────────────────────────────────────────────────┐   │   │
│  │  │  LOCATION CONDITIONS                                            │   │   │
│  │  │  InZone │ InBiome │ NearLocation │ InWorld                      │   │   │
│  │  └─────────────────────────────────────────────────────────────────┘   │   │
│  │                                                                         │   │
│  │  ┌─────────────────────────────────────────────────────────────────┐   │   │
│  │  │  TIME CONDITIONS                                                │   │   │
│  │  │  TimeOfDay │ DayOfWeek │ DateRange                              │   │   │
│  │  └─────────────────────────────────────────────────────────────────┘   │   │
│  │                                                                         │   │
│  │  ┌─────────────────────────────────────────────────────────────────┐   │   │
│  │  │  STATE CONDITIONS                                               │   │   │
│  │  │  HasFlag │ HasVariable │ Cooldown                               │   │   │
│  │  └─────────────────────────────────────────────────────────────────┘   │   │
│  │                                                                         │   │
│  │  ┌─────────────────────────────────────────────────────────────────┐   │   │
│  │  │  RANDOM/CUSTOM CONDITIONS                                       │   │   │
│  │  │  Chance │ Script                                                │   │   │
│  │  └─────────────────────────────────────────────────────────────────┘   │   │
│  └─────────────────────────────────────────────────────────────────────────┘   │
│                                                                                 │
│  ┌─────────────────────────────────────────────────────────────────────────┐   │
│  │                         Serialization                                   │   │
│  │                                                                         │   │
│  │  ┌───────────────────────┐  ┌─────────────────────────────────────────┐│   │
│  │  │  ConditionSerializer  │  │  ConditionFactory<C>                    ││   │
│  │  │                       │  │  (Functional Interface)                 ││   │
│  │  │  + register()         │  │                                         ││   │
│  │  │  + deserialize()      │  │  + create(config): Condition<C>         ││   │
│  │  │  + serialize()        │  │                                         ││   │
│  │  └───────────────────────┘  └─────────────────────────────────────────┘│   │
│  └─────────────────────────────────────────────────────────────────────────┘   │
│                                                                                 │
│  ┌─────────────────────────────────────────────────────────────────────────┐   │
│  │                           Debug Support                                 │   │
│  │                                                                         │   │
│  │  ┌───────────────────────────────────────────────────────────────────┐ │   │
│  │  │   EvaluationTrace                                                 │ │   │
│  │  │                                                                   │ │   │
│  │  │   + conditionType: String                                         │ │   │
│  │  │   + passed: boolean                                               │ │   │
│  │  │   + children: List<EvaluationTrace>                               │ │   │
│  │  │   + toPrettyString(): String                                      │ │   │
│  │  └───────────────────────────────────────────────────────────────────┘ │   │
│  └─────────────────────────────────────────────────────────────────────────┘   │
│                                                                                 │
└─────────────────────────────────────────────────────────────────────────────────┘
```

---

## 4. SA-01: Hytale Adapter Components

> [!danger] This is the ONLY container with Hytale imports

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                         SA-01: HYTALE ADAPTER                                   │
│                    ** ONLY LOCATION WITH HYTALE IMPORTS **                      │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│  ┌─────────────────────────────────────────────────────────────────────────┐   │
│  │                      HytaleAdapterProvider                              │   │
│  │                   implements AccessorProvider                           │   │
│  │                                                                         │   │
│  │   - server: com.hytale.api.Server    ◄── Hytale import                  │   │
│  │                                                                         │   │
│  │   + getPlayerAccessor(): HytalePlayerAccessor                           │   │
│  │   + getEntityAccessor(): HytaleEntityAccessor                           │   │
│  │   + getItemAccessor(): HytaleItemAccessor                               │   │
│  │   + getInventoryAccessor(): HytaleInventoryAccessor                     │   │
│  │   + getWorldAccessor(): HytaleWorldAccessor                             │   │
│  │   + getEventAccessor(): HytaleEventAccessor                             │   │
│  │   + getSchedulerAccessor(): HytaleSchedulerAccessor                     │   │
│  │   + getStorageAccessor(): HytaleStorageAccessor                         │   │
│  │   + getUIAccessor(): HytaleUIAccessor                                   │   │
│  │   + getPlatformId(): "hytale"                                           │   │
│  └─────────────────────────────────────────────────────────────────────────┘   │
│                                      │                                          │
│     ┌────────────────────────────────┼────────────────────────────────┐        │
│     │                                │                                │        │
│     ▼                                ▼                                ▼        │
│  ┌─────────────────┐   ┌─────────────────────┐   ┌──────────────────────┐      │
│  │HytalePlayer     │   │HytaleEntity         │   │HytaleItem            │      │
│  │Accessor         │   │Accessor             │   │Accessor              │      │
│  │                 │   │                     │   │                      │      │
│  │implements       │   │implements           │   │implements            │      │
│  │PlayerAccessor   │   │EntityAccessor       │   │ItemAccessor          │      │
│  ├─────────────────┤   ├─────────────────────┤   ├──────────────────────┤      │
│  │                 │   │                     │   │                      │      │
│  │Uses:            │   │Uses:                │   │Uses:                 │      │
│  │hytale.Player    │   │hytale.Entity        │   │hytale.ItemStack      │      │
│  │hytale.Server    │   │hytale.ECS           │   │hytale.ItemRegistry   │      │
│  │                 │   │                     │   │                      │      │
│  │Converts to:     │   │Converts to:         │   │Converts to:          │      │
│  │PlayerData (DTO) │   │EntityData (DTO)     │   │ItemData (DTO)        │      │
│  └─────────────────┘   └─────────────────────┘   └──────────────────────┘      │
│                                                                                 │
│  ┌─────────────────┐   ┌─────────────────────┐   ┌──────────────────────┐      │
│  │HytaleInventory  │   │HytaleWorld          │   │HytaleEvent           │      │
│  │Accessor         │   │Accessor             │   │Accessor              │      │
│  │                 │   │                     │   │                      │      │
│  │Uses:            │   │Uses:                │   │Uses:                 │      │
│  │hytale.Inventory │   │hytale.World         │   │hytale.EventBus       │      │
│  │                 │   │hytale.Biome         │   │hytale.events.*       │      │
│  │                 │   │hytale.Zone          │   │                      │      │
│  └─────────────────┘   └─────────────────────┘   └──────────────────────┘      │
│                                                                                 │
│  ┌─────────────────────────────────────────────────────────────────────────┐   │
│  │                           Converters                                    │   │
│  │                                                                         │   │
│  │  ┌─────────────────────┐  ┌─────────────────────┐  ┌─────────────────┐ │   │
│  │  │  LocationConverter  │  │  ItemDataConverter  │  │ EventConverter  │ │   │
│  │  │                     │  │                     │  │                 │ │   │
│  │  │  Hytale Vec3 ↔      │  │  Hytale ItemStack ↔ │  │ Hytale Event ↔  │ │   │
│  │  │  LocationData       │  │  ItemData           │  │ EventData       │ │   │
│  │  └─────────────────────┘  └─────────────────────┘  └─────────────────┘ │   │
│  │                                                                         │   │
│  │  ┌─────────────────────┐  ┌─────────────────────┐                      │   │
│  │  │  PlayerConverter    │  │  EntityConverter    │                      │   │
│  │  │                     │  │                     │                      │   │
│  │  │  Hytale Player ↔    │  │  Hytale Entity ↔   │                      │   │
│  │  │  PlayerData         │  │  EntityData         │                      │   │
│  │  └─────────────────────┘  └─────────────────────┘                      │   │
│  └─────────────────────────────────────────────────────────────────────────┘   │
│                                                                                 │
│  ┌─────────────────────────────────────────────────────────────────────────┐   │
│  │                       Hytale API Imports                                │   │
│  │                   (ONLY location in codebase)                           │   │
│  │                                                                         │   │
│  │  import com.hytale.api.Server;                                          │   │
│  │  import com.hytale.api.entity.Player;                                   │   │
│  │  import com.hytale.api.entity.Entity;                                   │   │
│  │  import com.hytale.api.world.World;                                     │   │
│  │  import com.hytale.api.world.Zone;                                      │   │
│  │  import com.hytale.api.world.Biome;                                     │   │
│  │  import com.hytale.api.item.ItemStack;                                  │   │
│  │  import com.hytale.api.item.ItemRegistry;                               │   │
│  │  import com.hytale.api.inventory.Inventory;                             │   │
│  │  import com.hytale.api.event.EventBus;                                  │   │
│  │  import com.hytale.api.event.*;                                         │   │
│  │  import com.hytale.api.scheduler.Scheduler;                             │   │
│  └─────────────────────────────────────────────────────────────────────────┘   │
│                                                                                 │
└─────────────────────────────────────────────────────────────────────────────────┘
                                      │
                                      │ calls
                                      ▼
┌─────────────────────────────────────────────────────────────────────────────────┐
│                         HYTALE GAME ENGINE API                                  │
│                         (Alpha - Subject to Change)                             │
└─────────────────────────────────────────────────────────────────────────────────┘
```

---

## 5. Standalone Mod: Loot Table Engine

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                         LOOT TABLE ENGINE                                       │
│                         ** ZERO HYTALE IMPORTS **                               │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│  ┌─────────────────────────────────────────────────────────────────────────┐   │
│  │                          Public API                                     │   │
│  │                                                                         │   │
│  │  ┌───────────────────────────────────────────────────────────────────┐ │   │
│  │  │   LootTableEngine                                                 │ │   │
│  │  │                                                                   │ │   │
│  │  │   + registerTable(LootTable table)                                │ │   │
│  │  │   + getTable(String tableId): Optional<LootTable>                 │ │   │
│  │  │   + generateLoot(String tableId, LootContext ctx): List<LootDrop>│ │   │
│  │  │   + reloadTables()                                                │ │   │
│  │  └───────────────────────────────────────────────────────────────────┘ │   │
│  └─────────────────────────────────────────────────────────────────────────┘   │
│                                                                                 │
│  ┌─────────────────────────────────────────────────────────────────────────┐   │
│  │                          Core Model                                     │   │
│  │                                                                         │   │
│  │  ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────────────┐ │   │
│  │  │   LootTable     │  │   LootPool      │  │   LootEntry             │ │   │
│  │  │                 │  │                 │  │                         │ │   │
│  │  │   id: String    │  │   rolls: Range  │  │   type: EntryType       │ │   │
│  │  │   pools: List   │──▶   entries: List │──▶   weight: double        │ │   │
│  │  │   conditions    │  │   conditions    │  │   conditions            │ │   │
│  │  │   modifiers     │  │   bonusRolls    │  │   item/table/group      │ │   │
│  │  └─────────────────┘  └─────────────────┘  └─────────────────────────┘ │   │
│  │                                                                         │   │
│  │  ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────────────┐ │   │
│  │  │   LootDrop      │  │   LootContext   │  │   LootModifier          │ │   │
│  │  │   (Result)      │  │   (Input)       │  │   (Post-processing)     │ │   │
│  │  │                 │  │                 │  │                         │ │   │
│  │  │   itemId: String│  │   playerId: UUID│  │   enchant()             │ │   │
│  │  │   count: int    │  │   luckValue: int│  │   setDamage()           │ │   │
│  │  │   quality: int  │  │   contextData   │  │   applyNbt()            │ │   │
│  │  │   metadata: Map │  │                 │  │                         │ │   │
│  │  └─────────────────┘  └─────────────────┘  └─────────────────────────┘ │   │
│  └─────────────────────────────────────────────────────────────────────────┘   │
│                                                                                 │
│  ┌─────────────────────────────────────────────────────────────────────────┐   │
│  │                        Entry Types                                      │   │
│  │                                                                         │   │
│  │  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐    │   │
│  │  │ ItemEntry   │  │ TableEntry  │  │ GroupEntry  │  │ EmptyEntry  │    │   │
│  │  │             │  │             │  │             │  │             │    │   │
│  │  │ Drops item  │  │ Rolls other │  │ All entries │  │ Nothing     │    │   │
│  │  │             │  │ table       │  │ drop        │  │             │    │   │
│  │  └─────────────┘  └─────────────┘  └─────────────┘  └─────────────┘    │   │
│  └─────────────────────────────────────────────────────────────────────────┘   │
│                                                                                 │
│  ┌─────────────────────────────────────────────────────────────────────────┐   │
│  │                       Condition Integration                             │   │
│  │                                                                         │   │
│  │   Uses SF-03 Condition Framework for drop conditions:                   │   │
│  │                                                                         │   │
│  │   - PlayerLevelCondition (has_level)                                    │   │
│  │   - RandomChanceCondition (random_chance)                               │   │
│  │   - BiomeCondition (in_biome)                                           │   │
│  │   - KilledByPlayerCondition (killed_by_player)                          │   │
│  │                                                                         │   │
│  └─────────────────────────────────────────────────────────────────────────┘   │
│                                                                                 │
│  ┌─────────────────────────────────────────────────────────────────────────┐   │
│  │                       Weighted Selection                                │   │
│  │                                                                         │   │
│  │   Uses SF-02 Core Library WeightedSelector:                             │   │
│  │                                                                         │   │
│  │   WeightedSelector<LootEntry> selector = DefaultWeightedSelector.get(); │   │
│  │   LootEntry entry = selector.selectOne(pool.getEntries(), random);      │   │
│  │                                                                         │   │
│  └─────────────────────────────────────────────────────────────────────────┘   │
│                                                                                 │
│  ┌─────────────────────────────────────────────────────────────────────────┐   │
│  │                    Dependencies (Platform-Agnostic)                     │   │
│  │                                                                         │   │
│  │   ┌─────────────────────────────────────────────────────────────────┐  │   │
│  │   │  SF-01: Accessor API (for LootContext → PlayerAccessor)         │  │   │
│  │   │  SF-02: Core Library (WeightedSelector)                         │  │   │
│  │   │  SF-03: Condition Framework (drop conditions)                   │  │   │
│  │   └─────────────────────────────────────────────────────────────────┘  │   │
│  │                                                                         │   │
│  │   NO HYTALE IMPORTS - Uses only abstracted interfaces                   │   │
│  │                                                                         │   │
│  └─────────────────────────────────────────────────────────────────────────┘   │
│                                                                                 │
└─────────────────────────────────────────────────────────────────────────────────┘
```

---

## 6. Standalone Mod: PoE Item System

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                          POE ITEM SYSTEM                                        │
│                         ** ZERO HYTALE IMPORTS **                               │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│  ┌─────────────────────────────────────────────────────────────────────────┐   │
│  │                          Affix Engine                                   │   │
│  │                                                                         │   │
│  │  ┌────────────────────────────────────────────────────────────────────┐│   │
│  │  │   AffixEngine                                                      ││   │
│  │  │                                                                    ││   │
│  │  │   + registerAffix(AffixDefinition affix)                           ││   │
│  │  │   + rollAffixes(ItemData base, RarityData rarity): AffixedItem     ││   │
│  │  │   + rerollPrefix(AffixedItem item): AffixedItem                    ││   │
│  │  │   + rerollSuffix(AffixedItem item): AffixedItem                    ││   │
│  │  │   + augment(AffixedItem item): AffixedItem                         ││   │
│  │  └────────────────────────────────────────────────────────────────────┘│   │
│  │                                                                         │   │
│  │  ┌─────────────────────┐  ┌─────────────────────┐  ┌─────────────────┐ │   │
│  │  │  AffixDefinition    │  │  AffixTier          │  │  StatModifier   │ │   │
│  │  │                     │  │                     │  │                 │ │   │
│  │  │  id, type, name     │  │  tier: 1-10         │  │  stat: String   │ │   │
│  │  │  applicableTo: List │  │  levelReq: int      │  │  min/max: int   │ │   │
│  │  │  tiers: List<Tier>  │  │  weight: int        │  │  type: FLAT/INC │ │   │
│  │  │  groups: List       │  │  modifiers: List    │  │                 │ │   │
│  │  └─────────────────────┘  └─────────────────────┘  └─────────────────┘ │   │
│  └─────────────────────────────────────────────────────────────────────────┘   │
│                                                                                 │
│  ┌─────────────────────────────────────────────────────────────────────────┐   │
│  │                          Socket System                                  │   │
│  │                                                                         │   │
│  │  ┌─────────────────────┐  ┌─────────────────────┐  ┌─────────────────┐ │   │
│  │  │  SocketedItem       │  │  Socket             │  │  SocketLink     │ │   │
│  │  │                     │  │                     │  │                 │ │   │
│  │  │  sockets: List      │  │  color: R/G/B/W     │  │  socket1: int   │ │   │
│  │  │  links: List        │  │  linkedTo: int?     │  │  socket2: int   │ │   │
│  │  │  gems: Map<int,Gem> │  │  gemId: String?     │  │                 │ │   │
│  │  └─────────────────────┘  └─────────────────────┘  └─────────────────┘ │   │
│  └─────────────────────────────────────────────────────────────────────────┘   │
│                                                                                 │
│  ┌─────────────────────────────────────────────────────────────────────────┐   │
│  │                      Rarity & Crafting Currencies                       │   │
│  │                                                                         │   │
│  │  ┌─────────────────────┐  ┌────────────────────────────────────────┐   │   │
│  │  │  RarityData         │  │  CraftingCurrency                      │   │   │
│  │  │                     │  │                                        │   │   │
│  │  │  NORMAL (0 affixes) │  │  TransmutationOrb (Normal → Magic)     │   │   │
│  │  │  MAGIC (1-2 affixes)│  │  AlterationOrb (Reroll Magic)          │   │   │
│  │  │  RARE (3-6 affixes) │  │  AlchemyOrb (Normal → Rare)            │   │   │
│  │  │  UNIQUE (fixed)     │  │  ChaosOrb (Reroll Rare)                │   │   │
│  │  │                     │  │  ExaltedOrb (Add affix to Rare)        │   │   │
│  │  └─────────────────────┘  │  AnnulmentOrb (Remove affix)           │   │   │
│  │                           │  DivineOrb (Reroll values)             │   │   │
│  │                           └────────────────────────────────────────┘   │   │
│  └─────────────────────────────────────────────────────────────────────────┘   │
│                                                                                 │
│  ┌─────────────────────────────────────────────────────────────────────────┐   │
│  │                    Dependencies (Platform-Agnostic)                     │   │
│  │                                                                         │   │
│  │   SF-01: Accessor API (ItemData DTOs)                                   │   │
│  │   SF-02: Core Library (WeightedSelector for tier selection)             │   │
│  │   SF-03: Condition Framework (optional, for affix conditions)           │   │
│  │                                                                         │   │
│  └─────────────────────────────────────────────────────────────────────────┘   │
│                                                                                 │
└─────────────────────────────────────────────────────────────────────────────────┘
```

---

## 7. Complete Dependency Graph

```
┌───────────────────────────────────────────────────────────────────────────────┐
│                     COMPONENT DEPENDENCY OVERVIEW                             │
└───────────────────────────────────────────────────────────────────────────────┘

                              LOTR CORE
                                  │
     ┌──────────┬─────────────────┼─────────────────┬──────────┐
     ▼          ▼                 ▼                 ▼          ▼
┌─────────┐ ┌─────────┐     ┌─────────────┐   ┌─────────┐ ┌─────────┐
│Quest    │ │Loot     │     │PoE Item     │   │Passive  │ │Work     │
│Book     │ │Table    │     │System       │   │Skill    │ │System   │
│Lite     │ │Engine   │     │             │   │Tree     │ │         │
└────┬────┘ └────┬────┘     └──────┬──────┘   └────┬────┘ └────┬────┘
     │           │                 │               │           │
     │           │                 │               │           │
     └─────┬─────┴────────┬────────┴───────┬───────┴───────────┘
           │              │                │
           ▼              ▼                ▼
┌──────────────────────────────────────────────────────────────────┐
│                    SF-03: Condition Framework                    │
│                                                                  │
│  Condition<C> │ AndCondition │ OrCondition │ NotCondition       │
│  HasLevel │ HasItem │ InZone │ TimeOfDay │ Chance │ etc.        │
└────────────────────────────────┬─────────────────────────────────┘
                                 │
                                 ▼
┌──────────────────────────────────────────────────────────────────┐
│                    SF-02: Core Library                           │
│                                                                  │
│  WeightedSelector │ RateLimiter │ ProgressTracker │ Result<T,E> │
│  ConfigSerializer │ ExecutionTrace │ Validators                 │
└────────────────────────────────┬─────────────────────────────────┘
                                 │
                                 ▼
┌──────────────────────────────────────────────────────────────────┐
│                    SF-01: Accessor API                           │
│                                                                  │
│  AccessorProvider │ PlayerAccessor │ ItemAccessor │ WorldAccessor│
│  EventAccessor │ InventoryAccessor │ SchedulerAccessor          │
│  PlayerData │ LocationData │ ItemData │ EventData (DTOs)        │
│                                                                  │
│  ╔════════════════════════════════════════════════════════════╗ │
│  ║               ** ZERO HYTALE IMPORTS **                    ║ │
│  ╚════════════════════════════════════════════════════════════╝ │
└────────────────────────────────┬─────────────────────────────────┘
                                 │
                                 │ implemented by
                                 ▼
┌──────────────────────────────────────────────────────────────────┐
│                    SA-01: Hytale Adapter                         │
│                                                                  │
│  HytaleAdapterProvider │ HytalePlayerAccessor │ HytaleItemAccessor│
│  HytaleWorldAccessor │ HytaleEventAccessor │ Converters         │
│                                                                  │
│  ╔════════════════════════════════════════════════════════════╗ │
│  ║        ** ONLY LOCATION WITH HYTALE IMPORTS **             ║ │
│  ╚════════════════════════════════════════════════════════════╝ │
└────────────────────────────────┬─────────────────────────────────┘
                                 │
                                 │ calls
                                 ▼
┌──────────────────────────────────────────────────────────────────┐
│                    Hytale Game Engine API                        │
│                    (Alpha - Subject to Change)                   │
└──────────────────────────────────────────────────────────────────┘
```

---

## Related Diagrams

- [C1: System Context](C1-system-context.md) - Zooms out to show external actors
- [C2: Container Diagram](C2-container.md) - High-level containers

---

## Related Documents

- [[../../00-Argonath-Specifications/00-Architecture/00-index|Architecture Index]]
- [[standalone-framework/SF-01-accessor-api|SF-01: Accessor API]]
- [[standalone-framework/SF-02-core-lib|SF-02: Core Library]]
- [[standalone-framework/SF-03-condition-framework|SF-03: Condition Framework]]
- [[standalone-adapter/SA-01-hytale-adapter|SA-01: Hytale Adapter]]
- [[standalone-mods/SM-07-loot-table-engine|Loot Table Engine]]
- [[standalone-mods/SM-08-poe-item-system|PoE Item System]]
