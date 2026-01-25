# Page: Marketplace

> Player-to-player auction house with browsing, bidding, and selling.

## Context
- **Domain**: 02-Economy
- **Spec Reference**: `02-Economy/10-marketplace-system.md`
- **Type**: Page
- **Layout**: `layout-sidebar`

## Trigger
- NPC interaction (Auctioneer)
- Command `/market`

## Dimensions
- **Container**: 900px width, 650px height
- **Main Panel**: 65% (browse)
- **Sidebar**: 35% (details/cart)

## ASCII Wireframe

```
┌────────────────────────────────────────────────────────────────────────────────────────┐
│░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│
│░░┌──────────────────────────────────────────────────────────────────────────────────┐░░│
│░░│                         MARKETPLACE - Bree Auction House                        │░░│
│░░├──────────────────────────────────────────────────────────────────────────────────┤░░│
│░░│  [Browse]  [My Auctions (3)]  [My Bids (2)]  [Sell Item]                        │░░│
│░░├───────────────────────────────────────────────────┬──────────────────────────────┤░░│
│░░│                                                   │                              │░░│
│░░│  Search: [________________] [🔍]                  │   ITEM DETAILS               │░░│
│░░│                                                   │                              │░░│
│░░│  Category: [Weapons ▼]  Rarity: [All ▼]          │   ┌──────────────────────┐   │░░│
│░░│  Level: [10 ▼] to [50 ▼]  Sort: [Price ▼]        │   │    [Item Icon]       │   │░░│
│░░│                                                   │   │    Mithril Sword     │   │░░│
│░░│  ┌─────────────────────────────────────────────┐ │   └──────────────────────┘   │░░│
│░░│  │ ITEM              SELLER    PRICE    TIME   │ │                              │░░│
│░░│  ├─────────────────────────────────────────────┤ │   Epic One-Handed Sword      │░░│
│░░│  │ [■] Mithril Sword Aragorn   500g     2h     │ │   Level 40 Required          │░░│
│░░│  ├─────────────────────────────────────────────┤ │                              │░░│
│░░│  │ [■] Elven Bow     Legolas   350g     5h     │ │   +45 Physical Power         │░░│
│░░│  ├─────────────────────────────────────────────┤ │   +12 Critical Rate          │░░│
│░░│  │ [■] Dwarf Axe     Gimli     275g     12h    │ │                              │░░│
│░░│  ├─────────────────────────────────────────────┤ │   ─────────────────────      │░░│
│░░│  │ [■] Ranger Cloak  Strider   150g     1d     │ │                              │░░│
│░░│  ├─────────────────────────────────────────────┤ │   Current Bid: 450g          │░░│
│░░│  │ [■] Healing Potion Sam      5g       3d     │ │   Buyout: 500g               │░░│
│░░│  └─────────────────────────────────────────────┘ │   Ends in: 1h 45m            │░░│
│░░│                                                   │                              │░░│
│░░│  Page: [< 1 2 3 4 5 >]    Showing 1-10 of 156    │   Your Bid: [____]           │░░│
│░░│                                                   │   [Place Bid]  [Buyout]      │░░│
│░░│                                                   │                              │░░│
│░░├───────────────────────────────────────────────────┴──────────────────────────────┤░░│
│░░│  Your Gold: 1,234g                                                    [Close]   │░░│
│░░└──────────────────────────────────────────────────────────────────────────────────┘░░│
└────────────────────────────────────────────────────────────────────────────────────────┘
```

## ASCII Wireframe (Sell Tab)

```
┌──────────────────────────────────────────────────────────────────────────────┐
│  [Browse]  [My Auctions (3)]  [My Bids (2)]  [Sell Item]                    │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│  CREATE LISTING                                                             │
│  ═══════════════════════════════════════════════════════════════════════    │
│                                                                              │
│  Drag item here:                                                            │
│  ┌─────────────────────────────────────────┐                                │
│  │                                         │                                │
│  │     [  Drop Item to Sell  ]             │                                │
│  │                                         │                                │
│  └─────────────────────────────────────────┘                                │
│                                                                              │
│  OR select from inventory:                                                  │
│  ┌───┬───┬───┬───┬───┬───┬───┬───┐                                         │
│  │[■]│[■]│[■]│[■]│[■]│[■]│[■]│[■]│                                         │
│  └───┴───┴───┴───┴───┴───┴───┴───┘                                         │
│                                                                              │
│  ─────────────────────────────────────────────────────                      │
│                                                                              │
│  Starting Price: [_______] g    Buyout Price: [_______] g                   │
│                                                                              │
│  Duration: [ 12 hours ▼]        Listing Fee: 5g                             │
│                                                                              │
│  [Cancel]                                          [Create Listing]         │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

## Structure

```
page-overlay
└── container.marketplace-page
    ├── container-title → "MARKETPLACE - {{$locationName}}"
    └── container-contents
        ├── nav.tabs#market-tabs
        │   data-tabs="browse:Browse:browse-content,
        │              my-auctions:My Auctions ({{$myAuctionCount}}):my-auctions-content,
        │              my-bids:My Bids ({{$myBidCount}}):my-bids-content,
        │              sell:Sell Item:sell-content"
        │
        ├── div.tab-content#browse-content
        │   ├── div.browse-main (flex-weight: 65)
        │   │   ├── div.search-bar
        │   │   │   ├── input#search-query.c-input.search
        │   │   │   └── button#btn-search → "🔍"
        │   │   ├── div.filter-bar
        │   │   │   ├── select#filter-category
        │   │   │   ├── select#filter-rarity
        │   │   │   ├── select#filter-level-min
        │   │   │   ├── select#filter-level-max
        │   │   │   └── select#sort-by
        │   │   ├── div.listing-table
        │   │   │   ├── div.table-header
        │   │   │   └── div.table-body
        │   │   │       └── {{#each listings}}
        │   │   │           └── widget-auction-listing
        │   │   │       {{/each}}
        │   │   └── widget-pagination
        │   │
        │   └── div.browse-sidebar (flex-weight: 35)
        │       └── div.item-details-panel
        │           ├── widget-item-tooltip.expanded
        │           ├── div.auction-info
        │           │   ├── p → "Current Bid: {{$currentBid}}"
        │           │   ├── p → "Buyout: {{$buyout}}"
        │           │   └── p → "Ends in: {{$timeRemaining}}"
        │           └── div.bid-actions
        │               ├── input#bid-amount
        │               ├── button#btn-bid → "Place Bid"
        │               └── button#btn-buyout → "Buyout"
        │
        ├── div.tab-content#my-auctions-content → ...
        ├── div.tab-content#my-bids-content → ...
        └── div.tab-content#sell-content
            ├── div.sell-item-dropzone
            ├── widget-item-grid.inventory-preview
            ├── div.sell-options
            │   ├── c-form-field → Starting Price
            │   ├── c-form-field → Buyout Price
            │   ├── c-dropdown → Duration
            │   └── p.listing-fee → "Listing Fee: {{$fee}}"
            └── div.sell-actions
                ├── button#btn-cancel → "Cancel"
                └── button#btn-create-listing → "Create Listing"
```

## Components Used

| Component | Count | Purpose |
|-----------|-------|---------|
| `c-tab-nav` | 1 | Tab switching |
| `widget-auction-listing` | N | Listing rows |
| `widget-item-tooltip` | 1 | Item details |
| `widget-pagination` | 1 | Page navigation |
| `widget-currency-display` | 1 | Player gold |
| `c-input` | 5+ | Search, bid, prices |
| `c-dropdown` | 6+ | Filters |
| `c-button` | 6+ | Actions |

## Data Bindings

| Variable | Type | Source |
|----------|------|--------|
| `$locationName` | String | Current auction house |
| `$listings` | List | AuctionService |
| `$selectedListing` | Object | Currently selected |
| `$myAuctions` | List | Player's listings |
| `$myBids` | List | Player's bids |
| `$playerGold` | Number | Currency |
| `$filters` | Object | Current filter state |

## Interactions

| Element | Event | Action |
|---------|-------|--------|
| Listing row | Click | Select, show details |
| `#btn-bid` | Click | Place bid (with validation) |
| `#btn-buyout` | Click | Confirm buyout modal |
| Filters | Change | Refresh listing |
| Pagination | Click | Change page |
| Sell dropzone | Drop | Set item to sell |
| `#btn-create-listing` | Click | Create auction |

## States

### No Selection
- Sidebar shows "Select an item"

### Outbid
- My Bids shows warning indicator
- Bid amount highlighted

### Auction Won
- Notification popup
- Item in mailbox

### Insufficient Funds
- Bid/Buyout buttons disabled
- Warning message

## Styling Notes

- Listing rows: Compact, item icon + text
- Time remaining: Color coded (green/yellow/red)
- Price: Gold icon + amount
- Seller: Truncated, hover for full name
- Filter bar: Horizontal, wraps on small width
- Dropzone: Dashed border, hover highlight
