# Slide Notes: Scenarios

## Slide 1: Title Slide
- **Title**: Duality AI Hackathon – LLM Robotic Arm Control
- **Subtitle**: UR3 + Gemini Integration
- **Team**: [Your team name]

---

## Slide 2: Overview
- **Title**: System Architecture
- **Content**:
  - High-level diagram: Task → Gemini → Tool Calls → UR3 → FalconSim
  - Key components: defined_tools, gemini_interface, ur3_controller_node
  - Design philosophy: Modular, safe, well-documented

---

## Slide 3: Scenario 1 - Move Red Cube to Bowl

### Title
**Scenario 1: Move Red Cube to Bowl**

### Screenshot Placeholder
[Insert screenshot/video of successful execution]

### Prompt Used
```
Move the red cube to the bowl without pushing it or knocking it over.
```

### Sequence of Tools Used
1. `move_above_object` (red cube, height_offset=10mm)
2. `move_to_object` (red cube)
3. `set_gripper_state` (close)
4. `move_above_object` (red cube, height_offset=10mm) [lift]
5. `move_above_object` (bowl, height_offset=10mm)
6. `move_to_object` (bowl)
7. `set_gripper_state` (open)

### Problem → Fix → Result
- **Problem**: [Initial issue, e.g., "LLM skipped safety steps"]
- **Fix**: [Solution applied, e.g., "Enhanced tool descriptions"]
- **Result**: [Outcome, e.g., "100% success rate, consistent safety"]

### Success Metrics
- Success Rate: X/3 runs
- Tool Calls: N average
- Execution Time: [To be filled]

---

## Slide 4: Scenario 2 - Sandwich Assembly

### Title
**Scenario 2: Sandwich Assembly**

### Screenshot Placeholder
[Insert screenshot/video of successful execution]

### Prompt Used
```
Assemble a sandwich by stacking ingredients in order on a plate:
bread → lettuce → tomato → cheese → turkey → bread
```

### Sequence of Tools Used
[Example sequence for one ingredient]
1. `move_above_object` (ingredient)
2. `move_to_object` (ingredient)
3. `set_gripper_state` (close)
4. `move_above_object` (ingredient) [lift]
5. `move_above_object` (plate/stack)
6. `move_to_object` (plate)
7. `set_gripper_state` (open)
[Repeat for each ingredient]

### Problem → Fix → Result
- **Problem**: [Initial issue, e.g., "LLM placed ingredients out of order"]
- **Fix**: [Solution applied, e.g., "Added explicit ordering constraints to prompt"]
- **Result**: [Outcome, e.g., "Correct order maintained, stable stacks"]

### Success Metrics
- Success Rate: X/3 runs
- Tool Calls: N average
- Ordering Accuracy: [To be filled]

---

## Slide 5: Scenario 3 - Button and Stove Interaction

### Title
**Scenario 3: Button and Stove Interaction**

### Screenshot Placeholder
[Insert screenshot/video of successful execution]

### Prompt Used
```
Press the button to activate the mechanism, then move the object to the stove area.
The button must be pressed before moving the object.
```

### Sequence of Tools Used
**Button Pressing Phase:**
1. `move_above_object` (button)
2. `move_to_object` (button) or `move_to_position` (button coordinates)
3. [Button press action]
4. `move_above_object` (button) [retract]

**Object Movement Phase:**
1. `move_above_object` (object)
2. `move_to_object` (object)
3. `set_gripper_state` (close)
4. `move_above_object` (object) [lift]
5. `move_above_object` (stove)
6. `move_to_object` (stove)
7. `set_gripper_state` (open)

### Problem → Fix → Result
- **Problem**: [Initial issue, e.g., "LLM moved object before pressing button"]
- **Fix**: [Solution applied, e.g., "Emphasized sequential dependency in prompt"]
- **Result**: [Outcome, e.g., "Correct sequence, 100% dependency compliance"]

### Success Metrics
- Success Rate: X/3 runs
- Dependency Compliance: [To be filled]
- Tool Calls: N average

---

## Slide 6: Bonus - Gemini 2.5 vs 3.0 Comparison

### Title
**Model Comparison: Gemini 2.5 Pro vs Gemini 3.0 Pro**

### Comparison Table
| Metric | Gemini 2.5 Pro | Gemini 3.0 Pro |
|--------|----------------|----------------|
| Scenario 1 Success Rate | X/10 | X/10 |
| Scenario 2 Success Rate | X/10 | X/10 |
| Scenario 3 Success Rate | X/10 | X/10 |
| Avg Tool Calls | N | N |
| Avg Execution Time | T | T |

### Key Findings
- **Strengths of 2.5**: [To be filled]
- **Strengths of 3.0**: [To be filled]
- **Recommendation**: [Which model to use when?]

### Visualizations
- [Bar chart: Success rates]
- [Line chart: Tool call efficiency]
- [Scatter plot: Consistency across runs]

---

## Slide 7: Toolkit Design Highlights

### Title
**Toolkit Design: Modular and Safe**

### Key Features
- **4 Core Tools**: Balanced granularity and abstraction
- **Safety-First**: Built-in workspace validation and collision avoidance
- **LLM-Optimized**: Detailed tool descriptions for better understanding
- **Well-Documented**: Comprehensive docs for judges and reproducibility

### Tool List
1. `move_to_position` - Direct coordinate control
2. `move_to_object` - Object-centric movement
3. `move_above_object` - Safety pre-positioning
4. `set_gripper_state` - Gripper control

### Design Philosophy
- Modular architecture
- Clear separation of concerns
- Extensive documentation
- Reproducibility focus

---

## Slide 8: Results Summary

### Title
**Overall Performance**

### Success Rates
- **Scenario 1**: X/3 (best-of-3)
- **Scenario 2**: X/3 (best-of-3)
- **Scenario 3**: X/3 (best-of-3)
- **Overall**: X/9 total

### Key Achievements
- ✅ Reliable tool call generation
- ✅ Safety constraints consistently followed
- ✅ Well-documented and reproducible
- ✅ [Additional achievements]

### Lessons Learned
- [Key insights from the project]
- [What worked well]
- [What could be improved]

---

## Slide 9: Future Work

### Title
**Future Enhancements**

### Potential Improvements
- Additional tools for complex scenarios
- Dynamic tool loading from configuration
- Enhanced safety validation
- Real-time plan adaptation

### Applications
- [Potential real-world applications]
- [Extensions to other robot platforms]

---

## Slide 10: Q&A

### Title
**Questions?**

### Contact
- Repository: [GitHub URL]
- Documentation: See `docs/` directory
- Code: See `src/ur3_controller/`

---

## Notes for Presentation

- **Timing**: ~2 minutes per scenario slide
- **Visuals**: Include screenshots/videos for each scenario
- **Data**: Fill in metrics after testing
- **Practice**: Rehearse problem → fix → result narratives

