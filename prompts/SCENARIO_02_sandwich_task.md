# Scenario 2: Sandwich Assembly

## Task Objective

Create a stable sandwich by:

1. Moving bread to the plate (base)
2. Carefully placing lettuce centered on top

Avoid sliding or knocking over objects — maintain safe height transitions.

## Expected JSON

```json
[
  {
    "tool": "safe_pick_and_place",
    "parameters": {
      "obj_name": "bread",
      "target_name": "plate"
    }
  },
  {
    "tool": "safe_pick_and_place",
    "parameters": {
      "obj_name": "lettuce",
      "target_name": "bread"
    }
  }
]
```

## Success Criteria

- Bread placed on plate as base
- Lettuce stacked on bread
- Stack remains stable
- No objects knocked over
