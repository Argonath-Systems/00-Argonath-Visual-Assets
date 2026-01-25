# HUD: NPC Dialogue

> Dialogue interface for NPC conversations with choices.

## Context
- **Domain**: 05-Quests
- **Spec Reference**: `05-Quests/21-npc-dialogue-hud.md`
- **Type**: HUD Widget (Modal-like)
- **Position**: Bottom-center, overlays gameplay

## Trigger
- Interact with NPC (E key)
- Quest giver click

## Dimensions
- **Container**: 700px width, 300px height
- **Position**: Centered horizontally, Bottom: 50px

## ASCII Wireframe

```
                                                                              
┌────────────────────────────────────────────────────────────────────────────┐
│                                                                            │
│   ┌────────────┐                                                           │
│   │            │   GANDALF THE GREY                                        │
│   │  [Avatar]  │   ════════════════════                                    │
│   │            │                                                           │
│   └────────────┘   "A wizard is never late, nor is he early. He arrives   │
│                     precisely when he means to."                           │
│                                                                            │
│   ─────────────────────────────────────────────────────────────────────    │
│                                                                            │
│   [1] Tell me about the Ring.                              → (More info)   │
│                                                                            │
│   [2] I'm ready for the journey to Mordor.                 → (Quest)       │
│                                                                            │
│   [3] What news from the East?                             → (Lore)        │
│                                                                            │
│   [4] Goodbye.                                             → (End)         │
│                                                                            │
│                                                          [ESC to close]    │
└────────────────────────────────────────────────────────────────────────────┘
```

## ASCII Wireframe (Quest Offer)

```
┌────────────────────────────────────────────────────────────────────────────┐
│   ┌────────────┐                                                           │
│   │  [Avatar]  │   GANDALF THE GREY                                        │
│   └────────────┘   ════════════════════                                    │
│                                                                            │
│   "You must take the Ring to Mordor and cast it into the fires of Mount   │
│    Doom. This is a burden I cannot carry for you, Frodo."                  │
│                                                                            │
│   ─────────────────────────────────────────────────────────────────────    │
│                                                                            │
│   📜 QUEST: THE RING-BEARER'S JOURNEY                                      │
│   ───────────────────────────────────                                      │
│   • Travel to Mordor                                                       │
│   • Destroy the One Ring                                                   │
│                                                                            │
│   REWARDS:                                                                 │
│   [■] Phial of Galadriel   [■] 500 XP   [💰] 50g                          │
│                                                                            │
│                              [Accept Quest]    [Decline]                   │
└────────────────────────────────────────────────────────────────────────────┘
```

## Structure

```
div.hud-npc-dialogue[data-hyui-layer="modal"]
├── div.dialogue-container
│   ├── div.npc-portrait
│   │   └── img.portrait-image[src="{{$npc.portrait}}"]
│   │
│   ├── div.dialogue-content
│   │   ├── div.npc-header
│   │   │   └── p.npc-name → "{{$npc.name}}"
│   │   │
│   │   ├── div.dialogue-text
│   │   │   └── p.speech-text → "{{$currentText}}"
│   │   │
│   │   ├── div.dialogue-divider
│   │   │
│   │   └── {{#if showQuestOffer}}
│   │       div.quest-offer
│   │           ├── p.quest-title → "📜 QUEST: {{$quest.name}}"
│   │           ├── div.quest-objectives
│   │           │   └── {{#each quest.objectives}}
│   │           │       p → "• {{$text}}"
│   │           │   {{/each}}
│   │           ├── div.quest-rewards
│   │           │   ├── p → "REWARDS:"
│   │           │   └── div.reward-items
│   │           │       └── {{#each quest.rewards}}
│   │           │           widget-item-reward
│   │           │       {{/each}}
│   │           └── div.quest-actions
│   │               ├── button#btn-accept → "Accept Quest"
│   │               └── button#btn-decline → "Decline"
│   │   {{else}}
│   │       div.dialogue-choices
│   │           └── {{#each choices}}
│   │               button.dialogue-choice[data-choice="{{$id}}"]
│   │                   ├── span.choice-number → "[{{$index}}]"
│   │                   ├── span.choice-text → "{{$text}}"
│   │                   └── span.choice-type → "({{$type}})"
│   │           {{/each}}
│   │   {{/if}}
│   │
│   └── div.dialogue-footer
│       └── p.close-hint → "[ESC to close]"
```

## Components Used

| Component | Count | Purpose |
|-----------|-------|---------|
| `c-portrait` | 1 | NPC image |
| `c-button` | N | Dialogue choices |
| `widget-item-reward` | N | Quest rewards |

## Data Bindings

| Variable | Type | Source |
|----------|------|--------|
| `$npc` | Object | Current NPC |
| `$npc.name` | String | Display name |
| `$npc.portrait` | String | Portrait image |
| `$currentText` | String | Current dialogue |
| `$choices` | List | Available responses |
| `$showQuestOffer` | Boolean | Quest offer mode |
| `$quest` | Object | Quest being offered |

## Interactions

| Element | Event | Action |
|---------|-------|--------|
| Choice button | Click | Select dialogue option |
| Choice button | Hover | Highlight |
| Number key (1-9) | Press | Quick select choice |
| ESC | Press | Close dialogue |
| `#btn-accept` | Click | Accept quest |
| `#btn-decline` | Click | Return to dialogue |
| Continue prompt | Click/Space | Advance text |

## States

### Normal Dialogue
- Portrait + text + choices

### Quest Offer
- Quest details panel
- Accept/Decline buttons
- Rewards preview

### Shop NPC
- Opens shop interface
- Dialogue continues in background

### Long Text
- Text types out (typewriter effect)
- Click to complete
- Or auto-advance

### No Choices
- Single "Continue" or "Goodbye"

## Styling Notes

- Background: Dark semi-transparent
- Portrait: 80px × 100px, left side
- NPC name: Gold, larger font
- Dialogue text: White, normal font
- Choices: Numbered, hover highlight
- Choice type badge: Colored (Quest=yellow, Lore=blue)
- Quest section: Bordered box
- Reward items: 32px icons inline
- Typewriter effect: 30ms per character
