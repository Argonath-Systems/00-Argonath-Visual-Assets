# Quest Tracker: Integration Specification

> Technical guide for integrating the `quest-tracker.hyuiml` with Hytale's Java backend.

## 1. Controller Definition

Create a controller class extending the base HUD widget class.

**File**: `src/main/java/.../client/gui/hud/QuestTrackerWidget.java`

```java
package com.lordofthetales.client.gui.hud;

import com.lordofthetales.client.ui.HyUIWidget;
import com.lordofthetales.common.quests.QuestService;
import com.lordofthetales.common.quests.QuestState;
import java.util.stream.Collectors;

public class QuestTrackerWidget extends HyUIWidget {
    
    private final QuestService questService;

    public QuestTrackerWidget(QuestService questService) {
        super("hud/quest/quest-tracker.hyuiml");
        this.questService = questService;
    }

    @Override
    public Object getModel() {
        // Collect active tracked quests
        List<QuestState> activeQuests = questService.getTrackedQuests();
        
        Map<String, Object> model = new HashMap<>();
        
        // 1. Tracked Quests List
        List<Map<String, Object>> trackedList = activeQuests.stream().map(q -> {
            Map<String, Object> questMap = new HashMap<>();
            questMap.put("id", q.getQuestId());
            questMap.put("name", q.getTitle());
            questMap.put("priority", q.getPriority()); // Optional sorting key
            
            // Objectives
            List<Map<String, Object>> objectives = q.getObjectives().stream().map(obj -> {
                Map<String, Object> objMap = new HashMap<>();
                objMap.put("text", obj.getDescription());
                objMap.put("complete", obj.isComplete());
                objMap.put("hasProgress", obj.hasNumericProgress());
                if(obj.hasNumericProgress()) {
                    objMap.put("progress", obj.getCurrentProgress());
                    objMap.put("maxProgress", obj.getMaxProgress());
                }
                return objMap;
            }).collect(Collectors.toList());
            
            questMap.put("objectives", objectives);
            return questMap;
        }).collect(Collectors.toList());

        model.put("trackedQuests", trackedList);
        
        // 2. Footer Stats
        model.put("count", activeQuests.size());
        model.put("max", QuestService.MAX_TRACKED_QUESTS); // e.g. 5

        return model;
    }

    @Override
    public void onTick() {
        // Optional: Poll for updates if not using event-driven refresh
        if (questService.hasUpdates()) {
            this.refresh();
        }
    }
}
```

## 2. Event Handling

Map the HyUI button events to widget methods.

```java
    @HyUIEventHandler("toggle-tracker")
    public void onToggleCollapse(HyUIEvent event) {
        // Toggle visibility state or CSS class
        this.toggleState("collapsed");
    }

    @HyUIEventHandler("open-quest-log")
    public void onOpenQuestLog(HyUIEvent event) {
        screenController.openScreen("quest_log");
    }

    @HyUIEventHandler("untrack")
    public void onUntrackQuest(HyUIEvent event) {
        String questId = event.getData("target"); // read data-target="{{$id}}"
        questService.untrackQuest(questId);
        this.refresh(); // Re-render model
    }

    @HyUIEventHandler("toggle-waypoint")
    public void onToggleWaypoint(HyUIEvent event) {
        String questId = event.getData("target");
        questService.toggleWaypoint(questId);
    }
```

## 3. Styles & Assets
Ensure the following are present in the asset pipeline:
- **HyUIML**: `assets/lordofthetales/ui/hud/quest/quest-tracker.hyuiml`
- **CSS**: `assets/lordofthetales/ui/styles/lotr-theme.bundle.css` (Must include `_hud.css` module)
- **Icons**:
    - Ensure unicode characters (📜, ⚙, 📍, ×) render correctly or replace with `<img>` tags if using custom textures.

## 4. Initialization
Register the widget in the HUD manager.

```java
// HUDManager.java
public void init() {
    this.addWidget(new QuestTrackerWidget(questService));
}
```
