# 5. Failures and Fixes

## Failure Case Template

For each failure, document:
1. **Failure Description**: What went wrong?
2. **Root Cause Analysis**: Why did it fail?
3. **Fix Applied**: What was changed?
4. **Result**: Did the fix work?

---

## Failure Case 1: [To be filled]

### Failure Description
[Describe what happened - e.g., "LLM skipped move_above_object and collided with object"]

### Root Cause Analysis
[Analyze why it happened - e.g., "Tool description didn't emphasize safety strongly enough"]

### Fix Applied
[Describe the fix - e.g., "Updated move_to_object description to explicitly require move_above_object first"]

### Result
[Did it work? - e.g., "Yes, subsequent runs consistently used move_above_object"]

---

## Failure Case 2: [To be filled]

### Failure Description
[To be filled]

### Root Cause Analysis
[To be filled]

### Fix Applied
[To be filled]

### Result
[To be filled]

---

## Failure Case 3: [To be filled]

### Failure Description
[To be filled]

### Root Cause Analysis
[To be filled]

### Fix Applied
[To be filled]

### Result
[To be filled]

---

## Common Failure Patterns

### Pattern 1: Skipping Safety Steps
- **Symptom**: LLM moves directly to objects without using `move_above_object`
- **Frequency**: [To be filled]
- **Fix**: Enhanced tool descriptions to emphasize safety
- **Status**: [Fixed / Partially Fixed / Ongoing]

### Pattern 2: Incorrect Gripper State
- **Symptom**: LLM attempts to grasp with gripper already closed, or moves with gripper open when holding object
- **Frequency**: [To be filled]
- **Fix**: [To be filled]
- **Status**: [To be filled]

### Pattern 3: Out-of-Order Actions
- **Symptom**: LLM performs actions in wrong sequence (e.g., moves object before pressing button)
- **Frequency**: [To be filled]
- **Fix**: [To be filled]
- **Status**: [To be filled]

### Pattern 4: Invalid JSON Output
- **Symptom**: Gemini returns markdown-wrapped JSON or explanatory text
- **Frequency**: [To be filled]
- **Fix**: Enhanced prompt with explicit JSON-only instruction, improved parsing
- **Status**: [To be filled]

### Pattern 5: Invalid Tool Names or Parameters
- **Symptom**: LLM generates tool calls with wrong tool names or missing parameters
- **Frequency**: [To be filled]
- **Fix**: [To be filled]
- **Status**: [To be filled]

---

## Iterative Improvement Process

### Initial State
- [Describe initial tool descriptions and prompts]

### Iteration 1
- **Changes**: [What was changed]
- **Result**: [Did it improve?]

### Iteration 2
- **Changes**: [What was changed]
- **Result**: [Did it improve?]

### Iteration 3
- **Changes**: [What was changed]
- **Result**: [Did it improve?]

---

## Lessons Learned

### What Worked Well
- [List successful strategies or fixes]

### What Didn't Work
- [List unsuccessful attempts]

### Key Insights
- [Important learnings about LLM behavior, tool design, or prompting]

---

## Future Improvements

### Potential Fixes Not Yet Implemented
- [List ideas for further improvements]

### Tool Extensions Needed
- [Any tools that should be added based on failures]

### Prompt Refinements
- [Suggestions for prompt improvements]

