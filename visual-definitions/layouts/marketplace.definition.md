# Layout: Marketplace

> Auction house layout with Buy/Sell/My Bids sections.

## Context
- **Type**: Layout Template
- **Purpose**: Player-to-player marketplace with dedicated sections
- **Trigger**: Auctioneer NPC interaction

## Dimensions
- **Container**: 950px width, 650px height
- **Tab Bar**: 100% width, 50px height
- **Content Area**: 100% width, remaining height

## ASCII Wireframe

```
┌────────────────────────────────────────────────────────────────────────────────────────────┐
│░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│
│░░┌──────────────────────────────────────────────────────────────────────────────────────┐░░│
│░░│  [💰] MARKETPLACE - Bree Auction House                                         [X]  │░░│
│░░├──────────────────────────────────────────────────────────────────────────────────────┤░░│
│░░│                                                                                      │░░│
│░░│  ┌────────────────────┐┌────────────────────┐┌────────────────────┐                  │░░│
│░░│  │    🛒 BUY          ││    📤 SELL         ││   📋 MY BIDS       │                  │░░│
│░░│  │   Browse & Bid     ││  List Your Items   ││  Active Auctions   │                  │░░│
│░░│  └────────────────────┘└────────────────────┘└────────────────────┘                  │░░│
│░░│                                                                                      │░░│
│░░├──────────────────────────────────────────────────────────────────────────────────────┤░░│
│░░│                                                                                      │░░│
│░░│                                                                                      │░░│
│░░│                         ┌────────────────────────────────┐                           │░░│
│░░│                         │                                │                           │░░│
│░░│                         │      TAB CONTENT AREA          │                           │░░│
│░░│                         │                                │                           │░░│
│░░│                         │   (Buy browser, Sell form,     │                           │░░│
│░░│                         │    or My Bids list)            │                           │░░│
│░░│                         │                                │                           │░░│
│░░│                         │                                │                           │░░│
│░░│                         └────────────────────────────────┘                           │░░│
│░░│                                                                                      │░░│
│░░│                                                                                      │░░│
│░░├──────────────────────────────────────────────────────────────────────────────────────┤░░│
│░░│  Your Gold: 💰 1,234g 56s 78c                                           [Close]     │░░│
│░░└──────────────────────────────────────────────────────────────────────────────────────┘░░│
└────────────────────────────────────────────────────────────────────────────────────────────┘
```

## Tab Sections

| Tab | Icon | Purpose |
|-----|------|---------|
| Buy | 🛒 | Browse listings, search, filter, bid/buyout |
| Sell | 📤 | Create new auction listings |
| My Bids | 📋 | Track active bids and won auctions |

## Structure

```
page-overlay
└── container.marketplace-layout
    ├── container-title
    │   ├── span.market-icon → "💰"
    │   ├── p → "MARKETPLACE - {{$locationName}}"
    │   └── button.close-btn → "×"
    │
    ├── nav.tabs.market-tabs#marketplace-tabs
    │   ├── button.tab-btn.large[data-tab="buy"]
    │   │   ├── span.tab-icon → "🛒"
    │   │   ├── span.tab-title → "BUY"
    │   │   └── span.tab-subtitle → "Browse & Bid"
    │   ├── button.tab-btn.large[data-tab="sell"]
    │   │   ├── span.tab-icon → "📤"
    │   │   ├── span.tab-title → "SELL"
    │   │   └── span.tab-subtitle → "List Your Items"
    │   └── button.tab-btn.large[data-tab="my-bids"]
    │       ├── span.tab-icon → "📋"
    │       ├── span.tab-title → "MY BIDS"
    │       ├── span.tab-subtitle → "Active Auctions"
    │       └── span.notification-badge → "{{$activeBidCount}}"
    │
    ├── div.tab-content-area
    │   ├── div.tab-content#buy-content[data-hyui-tab-id="buy"]
    │   │   └── {{@component:marketplace-buy}}
    │   ├── div.tab-content#sell-content[data-hyui-tab-id="sell"]
    │   │   └── {{@component:marketplace-sell}}
    │   └── div.tab-content#my-bids-content[data-hyui-tab-id="my-bids"]
    │       └── {{@component:marketplace-my-bids}}
    │
    └── div.market-footer
        ├── div.player-gold
        │   └── widget-currency-display[value="{{$playerGold}}"]
        └── button#btn-close → "Close"
```

## Tab Content: BUY

```
┌──────────────────────────────────────────────────────────────────────────────┐
│  Search: [_____________________] [🔍]    Category: [All ▼]  Rarity: [All ▼] │
│  Level: [Min ▼] to [Max ▼]               Sort: [Price: Low ▼]               │
├─────────────────────────────────────────────────┬────────────────────────────┤
│  LISTINGS                                       │  ITEM DETAILS              │
│  ───────────────────────────────────────────    │                            │
│  ┌────────────────────────────────────────┐    │  [Item Icon]               │
│  │ [■] Mithril Sword      500g     2h    │    │  Mithril Sword             │
│  ├────────────────────────────────────────┤    │  ───────────────           │
│  │ [■] Elven Bow          350g     5h    │    │  Epic Weapon               │
│  ├────────────────────────────────────────┤    │  +45 Power                 │
│  │ [■] Dwarf Axe          275g     12h   │    │                            │
│  └────────────────────────────────────────┘    │  Current Bid: 450g         │
│                                                 │  Buyout: 500g              │
│  [< 1 2 3 4 5 >]                               │                            │
│                                                 │  [Bid: ____] [Buyout]      │
└─────────────────────────────────────────────────┴────────────────────────────┘
```

## Tab Content: SELL

```
┌──────────────────────────────────────────────────────────────────────────────┐
│  CREATE NEW LISTING                                                          │
│  ═══════════════════════════════════════════════════════════════════════     │
│                                                                              │
│  ┌─────────────────────┐    Item: Mithril Ore (x50)                         │
│  │                     │    Suggested Price: 25g                             │
│  │  [Drop Item Here]   │                                                     │
│  │                     │    Starting Price: [_______] g                      │
│  └─────────────────────┘    Buyout Price:   [_______] g                      │
│                                                                              │
│  OR select from inventory:   Duration: [24 hours ▼]                          │
│  ┌───┬───┬───┬───┬───┬───┐                                                  │
│  │[■]│[■]│[■]│[■]│[■]│[■]│   Listing Fee: 2g 50s                            │
│  └───┴───┴───┴───┴───┴───┘                                                  │
│                                                                              │
│  [Cancel]                                    [Create Listing]                │
├──────────────────────────────────────────────────────────────────────────────┤
│  YOUR ACTIVE LISTINGS (3/10)                                                 │
│  ───────────────────────────────────────────────────────────────────────     │
│  [■] Elven Cloak        100g    1 bid     Ends: 5h     [Cancel]             │
│  [■] Healing Potion x10  50g    0 bids    Ends: 23h    [Cancel]             │
└──────────────────────────────────────────────────────────────────────────────┘
```

## Tab Content: MY BIDS

```
┌──────────────────────────────────────────────────────────────────────────────┐
│  ACTIVE BIDS                                                                 │
│  ═══════════════════════════════════════════════════════════════════════     │
│                                                                              │
│  ┌────────────────────────────────────────────────────────────────────────┐ │
│  │ [■] Mithril Sword      Your Bid: 450g    Status: WINNING    2h left   │ │
│  ├────────────────────────────────────────────────────────────────────────┤ │
│  │ [■] Dragon Scale       Your Bid: 200g    Status: OUTBID ⚠   5h left   │ │
│  │                        Current: 250g     [Raise Bid]                   │ │
│  └────────────────────────────────────────────────────────────────────────┘ │
│                                                                              │
│  WON AUCTIONS (Pending Pickup)                                              │
│  ─────────────────────────────────────────────────────────────────────────  │
│  ┌────────────────────────────────────────────────────────────────────────┐ │
│  │ [■] Ancient Tome       Won for: 75g      [Claim Item]                  │ │
│  └────────────────────────────────────────────────────────────────────────┘ │
│                                                                              │
│  BID HISTORY                                                   [View All]   │
│  ─────────────────────────────────────────────────────────────────────────  │
│  • Lost: Orc Banner (outbid) - 2 days ago                                   │
│  • Won: Steel Ingots x20 (150g) - 3 days ago                                │
└──────────────────────────────────────────────────────────────────────────────┘
```

## Data Bindings

| Variable | Type | Source |
|----------|------|--------|
| `$locationName` | String | Market NPC location |
| `$playerGold` | Object | Currency service |
| `$activeBidCount` | Number | Active bids badge |
| `$listings` | List | Auction service |
| `$myListings` | List | Player's listings |
| `$myBids` | List | Player's bids |
| `$wonAuctions` | List | Unclaimed wins |

## Interactions

| Element | Event | Action |
|---------|-------|--------|
| Tab | Click | Switch section |
| Listing row | Click | Show details |
| Bid button | Click | Place bid |
| Buyout button | Click | Instant purchase |
| Create Listing | Click | List item |
| Claim Item | Click | Transfer to inventory |

## Styling Notes

- Tabs: Large cards with icon + title + subtitle
- Active tab: Gold highlight
- My Bids badge: Red notification bubble
- Outbid warning: Yellow/orange highlight
- Won auctions: Green highlight
- Currency: Gold/silver/copper icons
- Footer: Fixed, always shows player gold
