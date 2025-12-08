# 3. Prompting Strategy

## Prompt Structure

### Components

1. **Task Description**: Natural language description of the manipulation goal
2. **Available Tools**: JSON schema of all available tools with descriptions
3. **Instructions**: Guidelines for the LLM on how to generate tool calls
4. **Output Format**: Explicit JSON array format specification

### Example Prompt Structure

```
You are controlling a UR3 robotic arm in a simulation environment. Your task is to complete the following manipulation task:

TASK:
[Task description from prompts/SCENARIO_*.md]

AVAILABLE TOOLS:
[Tool definitions from defined_tools.py]

INSTRUCTIONS:
1. Analyze the task and determine the sequence of tool calls needed
2. Consider safety: use move_above_object before moving to objects
3. Ensure gripper is open before grasping, closed when holding
4. Output ONLY a JSON array of tool calls

OUTPUT FORMAT:
[Example JSON array]
```

## How We Enforce JSON-Only Output

### Explicit Format Specification
- Clear instruction: "Output ONLY a valid JSON array"
- Example format provided in the prompt
- Warning against markdown code blocks or explanatory text

### Response Parsing
- `parse_gemini_response` function handles:
  - Removal of markdown code fences (```json ... ```)
  - JSON parsing with error handling
  - Validation of tool call structure

### Error Handling
- If JSON parsing fails, raise clear error with context
- Validate that each tool call has required fields
- Log parsing errors for debugging

## Preventing "Cheating" Prompts

### What We Avoid
- **Direct Task Completion**: We don't ask Gemini to "complete task 1 directly" without tool calls
- **Bypassing Tools**: We don't allow prompts that skip the tool call structure
- **Hidden Instructions**: We don't embed task solutions in the prompt

### What We Do
- **Tool-Only Execution**: All actions must go through defined tools
- **Explicit Tool Requirements**: Prompt emphasizes using the provided tools
- **Validation**: Tool calls are validated against tool definitions before execution

## Making Prompts Robust Across Runs

### Consistent Tool Descriptions
- Tool descriptions in `defined_tools.py` are stable and comprehensive
- Descriptions emphasize safety and best practices
- Examples of proper usage patterns included

### Scenario-Specific Hints
- Each scenario prompt (`prompts/SCENARIO_*.md`) includes:
  - Constraints and hints
  - Expected tool call patterns
  - Success criteria
- These hints guide the LLM without giving away the solution

### Iterative Refinement
- Initial prompts tested on simple tasks
- Refined based on failure modes
- Documented in `05_failures_and_fixes.md`

## Prompt Engineering Techniques

### 1. Safety Emphasis
- Tool descriptions repeatedly mention safety considerations
- Instructions explicitly require `move_above_object` before object interaction
- Examples show safe sequences

### 2. Sequential Guidance
- Tool descriptions explain common sequential patterns
- Example: "After moving to object, typically: close gripper, move above, move to destination"

### 3. Constraint Clarity
- Clear constraints in scenario prompts (e.g., "button must be pressed before moving object")
- Tool descriptions explain invariants (e.g., "gripper must be open before moving to new object")

### 4. Output Format Enforcement
- Multiple reminders to output JSON only
- Example format provided
- Parsing handles common formatting issues (markdown, whitespace)

## Prompt Variations

### Base Prompt
- Standard structure used for all scenarios
- Task description is the only variable component

### Scenario-Specific Additions
- Each scenario may add specific constraints or hints
- These are incorporated into the task description section

### Model-Specific Adjustments
- Gemini 2.5 vs 3.0 may require slight prompt adjustments
- Documented in bonus comparison section

## Evaluation of Prompt Quality

### Metrics
- **Success Rate**: How often the prompt leads to successful task completion
- **Tool Call Quality**: Are tool calls logical, safe, and efficient?
- **Consistency**: Do multiple runs with the same prompt produce similar results?

### Iteration Process
1. Test initial prompt
2. Analyze failures
3. Refine tool descriptions or prompt structure
4. Re-test
5. Document changes

## Best Practices

1. **Be Explicit**: Don't assume the LLM will infer constraints
2. **Provide Examples**: Show the expected output format
3. **Emphasize Safety**: Repeatedly mention safety considerations
4. **Validate Output**: Always parse and validate LLM responses
5. **Document Changes**: Track prompt iterations and their effects

