# Quest Designer Integration Specification

> **Target Implementation**: `QuestDesignerScreen` (Java)
> **Associated UI**: `pages/quest/quest-designer.hyuiml`

## 1. Data Model (Context)
The HyUIML template expects the following variables in the data context:

| Variable | Type | Description |
|----------|------|-------------|
| `$questName` | String | Name of the current quest |
| `$questId` | String | Unique ID of the quest |
| `$category` | String | Quest category/group |
| `$levelRange` | String | Recommended level (e.g. "10-15") |
| `$status` | String | e.g. "Draft", "Live" |
| `$zoom` | Number | Current zoom percentage (e.g. 100) |
| `$nodes` | List<Node> | List of node objects to render |

### Node Object Structure
Each item in `$nodes` must have:
```java
class NodeViewModel {
    String type;        // "start", "objective", "branch", "reward", "end"
    String label;       // Main text
    String subtitle;    // Optional sub-text
    int x;              // Canvas X position (pixels)
    int y;              // Canvas Y position (pixels)
    boolean selected;   // Selection state
}
```

## 2. Event Handlers
The controller must handle the following events (via ID or attribute):

| Element ID | Event | Expected Action |
|------------|-------|-----------------|
| `close-btn` | click | Close screen |
| `btn-new` | click | Create new quest |
| `btn-save` | click | Save quest data |
| `btn-load` | click | Open load dialog |
| `btn-export` | click | Export to JSON/Text |
| `btn-test` | click | Enter test mode |
| `zoom-in` | click | Increment zoom |
| `zoom-out` | click | Decrement zoom |
| `grid-toggle`| change| Toggle grid visibility |
| `snap-toggle`| change| Toggle snap-to-grid |

### Dynamic Events
*   **Node Dragging**: The controller must intercept drag events on `.quest-node` elements and update their `x/y` coordinates in the model.
*   **Node Selection**: Clicking a node should update `$selected` state and populate the properties panel.
*   **Palette Drag**: Dragging from `.palette-node` should instantiate a new node on drop.

## 3. Custom Component Requirements
**`QuestGraphBuilder`** (Recommended)
Since HyUI standard elements cannot draw connections lines, a custom component should be implemented to render the background grid and node connections.

*   **Placement**: It should replace or wrap the `div.quest-canvas`.
*   **Features**:
    *   Draw cubic bezier curves between node output/input sockets.
    *   Handle infinite scrolling/panning of the canvas area.
    *   Render the grid pattern efficiently.

## 4. CSS Classes Used
The following classes are defined in `_quest_designer.css` and should be preserved/toggled by the controller:

*   `.quest-node`: Main node container.
*   `[data-selected="true"]`: Selection highlighting style.
*   `[data-type="..."]`: Type-specific coloring (start, end, etc.).
