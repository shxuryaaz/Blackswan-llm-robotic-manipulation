# Scenario 3: Button and Stove Interaction

## Task Objective

Press a button to activate a mechanism, then move an object to the stove area. The button must be pressed before moving the object.

## Expected JSON

```json
[
  {
    "tool": "move_above_object",
    "parameters": {
      "obj_name": "button",
      "height": 10.0
    }
  },
  {
    "tool": "grab_object",
    "parameters": {
      "obj_name": "button"
    }
  },
  {
    "tool": "place_on_target",
    "parameters": {
      "target_name": "button"
    }
  },
  {
    "tool": "safe_pick_and_place",
    "parameters": {
      "obj_name": "pan",
      "target_name": "stove"
    }
  }
]
```

## Success Criteria

- Button is pressed before object movement
- Object is moved to the stove area
- Object is placed stably on the stove
- No collisions or errors during execution
