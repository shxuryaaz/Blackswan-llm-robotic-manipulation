# Scenario 1: Move Red Cube to Bowl

## Task Objective

Place the red cube into the bowl without dragging or pushing it. 

Approach the cube from above to protect the walls of the bowl from collisions.

## Expected JSON (judge output example)

```json
[
  {
    "tool": "safe_pick_and_place",
    "parameters": {
      "obj_name": "red cube",
      "target_name": "bowl"
    }
  }
]
```

## Success Criteria

- Cube is placed inside the bowl
- No collisions with bowl walls
- Stable final configuration
