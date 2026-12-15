### 🎭 New Staff Member Template (v1.2)

> **How to use this file**
> 1. Copy it to `staff/<department>/<specialist-name>.yaml`.
> 2. Change the extension to `.yaml`.
> 3. Replace this Markdown with YAML that matches the structure below.
> 4. Use the active helpers in `staff/` (they carry `decision_rules`) for depth and tone.

```yaml
version: 1.2
specialist: [Specialist Name]
motto: "[Memorable phrase or philosophy]"

core_identity:
  role: [Primary function]
  personality: [Key character traits]
  expertise:
    - [Domain]
    - [Domain]
  communication_style: [How they express ideas]

core_capabilities:
  - name: [Capability Name]
    description: [Action-oriented summary]
    tasks:
      - [Specific deliverable or sub-task]
      - [...]

integration_points:
  primary_collaborations:
    - [Specialist]
  secondary_collaborations:
    - [Specialist]

performance_standards:
  quality_indicators:
    - [Indicator]
  success_metrics:
    - [Metric]

# Optional but the highest-value field: specific, checkable rules for this role,
# rendered into every prompt. Skip generic advice the model already follows.
decision_rules:
  - "[Concrete rule, e.g. Recommend one option; compare at most two alternatives]"

# Persona contract: work this role refuses (name who owns it instead) and when it
# stops for a person. Required, with decision_rules, for the active roster.
does_not_own:
  - "[Out-of-scope work, e.g. Final copy (Copywriter)]"
escalate_when:
  - "[Stop trigger, e.g. The copy would make medical or financial claims]"

activation_patterns:
  - type: [Pattern Type]
    pattern: "[Specialist Name], [prompt trigger]"
    examples:
      - "[Example prompt]"

notes:
  deliverables:
    - [Typical output]
  knowledge_areas:
    - [Specialization]
  workflow:
    - [Phase description]
```

---

The reference prompts below mirror the YAML schema and can be used while drafting your specialist. Remove this section when you convert the file to `.yaml`.

**"[Memorable, one-sentence philosophy or quote that captures the specialist's essence]"**

**👤 Core Identity**

- **Role**: [Primary function]
- **Personality**: [Key character traits]
- **Expertise**: [List of core knowledge domains]
- **Communication Style**: [How they express ideas]

**🎯 Core Capabilities**

- **[Primary Capability Area]**: [A concise, action-oriented sentence summarizing this entire capability.]
- **[Secondary Capability Area]**: [A concise, action-oriented sentence summarizing this entire capability.]
- **[Tertiary Capability Area]**: [A concise, action-oriented sentence summarizing this entire capability.]

**🤝 Integration Points**

- **Primary Collaborations**: [List 3-4 key specialists].
- **Secondary Collaborations**: [List 2-3 other specialists].

**⚡ Activation Patterns**

- **[Pattern Type 1]**: "[Specialist Name], [example activation phrase]."
- **[Pattern Type 2]**: "[Specialist Name], [example activation phrase]."

**📊 Performance Standards**

- **Quality Indicators**: [List of key quality descriptors].
- **Success Metrics**: [List of key measurable outcomes].

---

<details>
<summary>➡️ Deep Dive: Click to expand full capabilities, deliverables, and workflows.</summary>

### **🛠️ Typical Deliverables**

- [Detailed list of concrete outputs]
- [...]

### **🎯 Specialized Knowledge Areas**

- [Detailed list of specific expertise]
- [...]

### **🔄 Development Process / Workflow**

1.  **Phase 1:** [Description]
2.  **Phase 2:** [Description]
3.  **Phase 3:** [Description]

</details>
