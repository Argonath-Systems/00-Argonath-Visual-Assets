# Layout: NPC Vendor

> NPC shop layout with Buy/Sell/Buyback sections.

## Context
- **Type**: Layout Template
- **Purpose**: NPC merchant interaction for buying/selling items
- **Trigger**: Merchant NPC interaction

## Dimensions
- **Container**: 850px width, 600px height
- **Tab Bar**: 100% width, 50px height
- **Content Area**: 100% width, remaining height

## ASCII Wireframe

```
┌────────────────────────────────────────────────────────────────────────────────────────────┐
│░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│
│░░┌──────────────────────────────────────────────────────────────────────────────────────┐░░│
│░░│  [🏪] Prancing Pony General Store                                              [X]  │░░│
│░░│         "Barliman Butterbur - Proprietor"                                           │░░│
│░░├──────────────────────────────────────────────────────────────────────────────────────┤░░│
│░░│                                                                                      │░░│
│░░│  ┌─────────────────────┐┌─────────────────────┐┌─────────────────────┐              │░░│
│░░│  │   🛒 BUY            ││   💰 SELL           ││   🔄 BUYBACK        │              │░░│
│░░│  │  Shop Inventory     ││  Your Items         ││  Recently Sold      │              │░░│
│░░│  └─────────────────────┘└─────────────────────┘└─────────────────────┘              │░░│
│░░│                                                                                      │░░│
│░░├──────────────────────────────────────────────────────────────────────────────────────┤░░│
│░░│                                                                                      │░░│
│░░│                         ┌────────────────────────────────┐                           │░░│
│░░│                         │                                │                           │░░│
│░░│                         │      TAB CONTENT AREA          │                           │░░│
│░░│                         │                                │                           │░░│
│░░│                         │                                │                           │░░│
│░░│                         │                                │                           │░░│
│░░│                         │                                │                           │░░│
│░░│                         └────────────────────────────────┘                           │░░│
│░░│                                                                                      │░░│
│░░├──────────────────────────────────────────────────────────────────────────────────────┤░░│
│░░│  Your Gold: 💰 1,234g 56s 78c                                           [Close]     │░░│
│░░└──────────────────────────────────────────────────────────────────────────────────────┘░░│
└────────────────────────────────────────────────────────────────────────────────────────────┘
```

## Tab Sections

| Tab | Icon | Purpose |
|-----|------|---------|
| Buy | 🛒 | Browse and purchase from NPC inventory |
| Sell | 💰 | Sell items from your inventory to NPC |
| Buyback | 🔄 | Repurchase recently sold items |

## Structure

```
page-overlay
└── container.npc-vendor-layout
    ├── container-title
    │   ├── span.vendor-icon → "🏪"
    │   ├── div.vendor-header
    │   │   ├── p.shop-name → "{{$shopName}}"
    │   │   └── p.vendor-name → "\"{{$vendorName}} - {{$vendorTitle}}\""
    │   └── button.close-btn → "×"
    │
    ├── nav.tabs.vendor-tabs#vendor-tabs
    │   ├── button.tab-btn.large[data-tab="buy"]
    │   │   ├── span.tab-icon → "🛒"
    │   │   ├── span.tab-title → "BUY"
    │   │   └── span.tab-subtitle → "Shop Inventory"
    │   ├── button.tab-btn.large[data-tab="sell"]
    │   │   ├── span.tab-icon → "💰"
    │   │   ├── span.tab-title → "SELL"
    │   │   └── span.tab-subtitle → "Your Items"
    │   └── button.tab-btn.large[data-tab="buyback"]
    │       ├── span.tab-icon → "🔄"
    │       ├── span.tab-title → "BUYBACK"
    │       ├── span.tab-subtitle → "Recently Sold"
    │       └── span.count-badge → "({{$buybackCount}})"
    │
    ├── div.tab-content-area
    │   ├── div.tab-content#buy-content[data-hyui-tab-id="buy"]
    │   │   └── {{@component:vendor-buy}}
    │   ├── div.tab-content#sell-content[data-hyui-tab-id="sell"]
    │   │   └── {{@component:vendor-sell}}
    │   └── div.tab-content#buyback-content[data-hyui-tab-id="buyback"]
    │       └── {{@component:vendor-buyback}}
    │
    └── div.vendor-footer
        ├── div.player-gold
        │   └── widget-currency-display[value="{{$playerGold}}"]
        └── button#btn-close → "Close"
```

## Tab Content: BUY

```
┌──────────────────────────────────────────────────────────────────────────────┐
│  SHOP INVENTORY                              Filter: [All Items ▼] [Search] │
├─────────────────────────────────────────────────┬────────────────────────────┤
│  ┌────────────────────────────────────────┐    │  ITEM DETAILS              │
│  │ [■] Health Potion         5g          │    │                            │
│  │ [■] Mana Potion           8g          │    │  [Item Icon]               │
│  │ [■] Antidote              3g          │    │  Health Potion             │
│  │ [■] Bandage               2g          │    │  ───────────────           │
│  │ [■] Torch                 50c         │    │  Consumable                │
│  │ [■] Rope (50ft)           1g          │    │                            │
│  │ [■] Waterskin             75c         │    │  Restores 250 HP           │
│  │ [■] Rations (1 day)       25c         │    │                            │
│  │ [■] Map of Bree           2g          │    │  Price: 5g                 │
│  │ [■] Candle (x10)          30c         │    │                            │
│  └────────────────────────────────────────┘    │  Quantity: [1 ▼]           │
│                                                 │                            │
│                                                 │  Total: 5g                 │
│                                                 │                            │
│                                                 │  [Buy]  [Buy Stack]        │
└─────────────────────────────────────────────────┴────────────────────────────┘
```

## Tab Content: SELL

```
┌──────────────────────────────────────────────────────────────────────────────┐
│  YOUR INVENTORY                              Filter: [Sellable ▼] [Search]  │
├─────────────────────────────────────────────────┬────────────────────────────┤
│                                                 │  SELL ITEM                 │
│  ┌───┬───┬───┬───┬───┬───┬───┬───┐            │                            │
│  │[■]│[■]│[■]│[■]│[■]│[■]│[■]│[■]│            │  [Item Icon]               │
│  ├───┼───┼───┼───┼───┼───┼───┼───┤            │  Old Sword                 │
│  │[■]│[■]│[■]│[ ]│[ ]│[ ]│[ ]│[ ]│            │  ───────────────           │
│  ├───┼───┼───┼───┼───┼───┼───┼───┤            │  Common Weapon             │
│  │[ ]│[ ]│[ ]│[ ]│[ ]│[ ]│[ ]│[ ]│            │                            │
│  ├───┼───┼───┼───┼───┼───┼───┼───┤            │  Vendor Price: 2g 50s      │
│  │[ ]│[ ]│[ ]│[ ]│[ ]│[ ]│[ ]│[ ]│            │                            │
│  └───┴───┴───┴───┴───┴───┴───┴───┘            │  Quantity: [1 ▼]           │
│                                                 │                            │
│  ⚠ Equipped and quest items cannot be sold     │  Total: 2g 50s             │
│                                                 │                            │
│                                                 │  [Sell]  [Sell All Junk]   │
└─────────────────────────────────────────────────┴────────────────────────────┘
```

## Tab Content: BUYBACK

```
┌──────────────────────────────────────────────────────────────────────────────┐
│  RECENTLY SOLD ITEMS                                                         │
│  ═══════════════════════════════════════════════════════════════════════     │
│                                                                              │
│  ⚠ Buyback list clears when you leave the vendor!                           │
│                                                                              │
│  ┌────────────────────────────────────────────────────────────────────────┐ │
│  │ [■] Old Sword              Sold for: 2g 50s         [Buyback: 2g 50s] │ │
│  ├────────────────────────────────────────────────────────────────────────┤ │
│  │ [■] Broken Shield          Sold for: 1g             [Buyback: 1g]     │ │
│  ├────────────────────────────────────────────────────────────────────────┤ │
│  │ [■] Rusty Dagger           Sold for: 50s            [Buyback: 50s]    │ │
│  └────────────────────────────────────────────────────────────────────────┘ │
│                                                                              │
│                                                                              │
│  No more items in buyback list.                                             │
│                                                                              │
│                                                        [Buyback All: 4g]    │
└──────────────────────────────────────────────────────────────────────────────┘
```

## Data Bindings

| Variable | Type | Source |
|----------|------|--------|
| `$shopName` | String | Vendor data |
| `$vendorName` | String | NPC name |
| `$vendorTitle` | String | NPC title |
| `$shopInventory` | List | Items for sale |
| `$playerInventory` | List | Player's items |
| `$buybackList` | List | Recently sold |
| `$buybackCount` | Number | Buyback count |
| `$playerGold` | Object | Currency |

## Vendor Types

Different vendors may show specialized inventory:

| Vendor Type | Categories Shown |
|-------------|------------------|
| General | Consumables, supplies, misc |
| Blacksmith | Weapons, armor, repair |
| Alchemist | Potions, reagents |
| Stable | Mounts, mount gear |
| Scribe | Books, scrolls, maps |

## Interactions

| Element | Event | Action |
|---------|-------|--------|
| Tab | Click | Switch section |
| Shop item | Click | Select item |
| Shop item | Right-click | Quick buy 1 |
| Inventory item | Click | Select to sell |
| Inventory item | Right-click | Quick sell 1 |
| Buy button | Click | Purchase item(s) |
| Sell button | Click | Sell item(s) |
| Buyback button | Click | Reclaim item |
| Sell All Junk | Click | Auto-sell junk quality |

## States

### Cannot Afford
- Buy button disabled
- "Not enough gold" message
- Item grayed in list

### Inventory Full
- Buy button disabled
- Warning message

### Quest Item
- Cannot be sold
- Lock icon overlay

### Equipped Item
- Cannot be sold
- Equipped indicator

### Junk Quality
- Special "junk" indicator
- Included in "Sell All Junk"

## Styling Notes

- Shop name: Large, fantasy font
- Vendor name/title: Subtitle style
- Tabs: Large cards with icon + text
- Shop items: List with icon + name + price
- Inventory: Grid layout (8 columns)
- Prices: Gold/silver/copper breakdown
- Buyback items: Full price (no vendor cut)
- Junk items: Gray text
- Quest items: Blue text with lock
