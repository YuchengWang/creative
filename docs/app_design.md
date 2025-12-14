# CreativeFlow: App Design Integration Document
**Based on "Creativity: Flow and the Psychology of Discovery and Invention" by Mihaly Csikszentmihalyi**

## 1. Core Features

Based on the textual analysis of the "Flow" experience and the traits of creative individuals, the application **CreativeFlow** will implement the following core features:

### A. The Flow Generator (Focus Module)
**Concept**: Facilitate the conditions for flow described in the text: *Clear goals, immediate feedback, and balance between challenge and skill.*
*   **Functionality**: 
    *   **Goal Setter**: Before any session, the user MUST define a specific, clear goal.
    *   **Challenge Slider**: User sets the perceived difficulty. If too high (Anxiety), the app suggests breaking it down. If too low (Boredom), the app suggests adding constraints (complexity).
    *   **Distraction Shield**: "Distractions are excluded from consciousness." A full-screen mode that blocks non-essential notifications.

### B. The Curiosity Catalyst (Daily Journal)
**Concept**: Cultivating curiosity and interest. *“Try to be surprised by something every day.”*
*   **Functionality**:
    *   **Daily Prompts**: 
        1.  "What surprised you today?"
        2.  "How did you surprise someone else?"
    *   **Streak Tracking**: rewarding the "habit" of curiosity.

### C. Energy Audit (Self-Reflection Tool)
**Concept**: Managing psychic energy. *"Start doing more of what you love, less of what you hate."*
*   **Functionality**:
    *   **Activity Logger**: Users log activities and tag them as "Energizing" or "Draining".
    *   **Pattern Recognition**: Weekly insights showing which domains/activities yield the most internal satisfaction ("Autotelic" experiences).

### D. Domain Mastery (Learning Tracker)
**Concept**: Internalizing the domain. *“It is impossible to be creative without having first internalized a domain.”*
*   **Functionality**:
    *   **Resource Library**: A structured way to organize notes, links, and inspirations for the user's chosen field.
    *   **Connection Mapper**: A visual tool to link disparate ideas (Divergent Thinking).

---

## 2. User Interaction Flow

### Phase 1: Morning Ignition (The Setup)
1.  **Notification**: "Wake up with a specific goal."
2.  **Action**: User opens app. dashboard shows a "Fresh Start".
3.  **Input**: User types the **One Big Goal** for the day.
4.  **Result**: The app locks this goal as the "North Star" on the main screen.

### Phase 2: Flow Sessions (The Work)
1.  **Trigger**: User initiates a work block.
2.  **Configuration**: User adjusts the "Challenge vs Skill" balance slider.
3.  **Execution**: Timer starts. Visual environment shifts to "Deep Flow" mode (minimalist).
4.  **Completion**: User rates the "Flow Quality" (Immediate Feedback).

### Phase 3: Evening Reflection (The Integration)
1.  **Trigger**: End of day.
2.  **Action**: "Curiosity Log" pops up. User enters their surprises.
3.  **Review**: App displays a summary of "Flow Time" vs "Drudgery".
4.  **Closing**: A quote from the text regarding creativity/complexity.

---

## 3. UI/UX Sketch

**Design Philosophy**: *Complexity (Differentiated yet Integrated)*. The design should be rich but unified.

### Visual Style
*   **Theme**: **"Luminous Void"**. Deep charcoal/black backgrounds representing the "void" of incubation, with glowing, vibrant neon accents (Cyan, Magenta) representing "Insight".
*   **Typography**: Clean, modern sans-serif (e.g., **Inter** or **Outfit**) to reduce cognitive load. High legibility is crucial for flow.
*   **Motion**: 
    *   *Fluid Transitions*: No hard cuts. Pages should "flow" into one another.
    *   *Micro-interactions*: Hovering over a task makes it glow louder. Completing a flow session triggers a "burst" of particles.

### Layout
*   **Dashboard**: Not a list, but a **Constellation**. The "Goal" is the central star. Orbiting planets represent the features (Journal, Flow, Audit).
*   **Focus Screen**: Extremely minimalist. Only the Goal text and a subtle, pulsing timer ring. No clocks, no other buttons.
*   **Journal**: Glassmorphism effect. Looks like writing on a transparent pane over a blurred, beautiful abstract background.

---

## 4. Technology Stack & Module Breakdown

To achieve the "Premium" and "Dynamic" feel, a web application using a modern component framework is recommended.

**Stack Recommendation**:
*   **Framework**: **Next.js** (React) - For server-side rendering, routing, and robust component architecture.
*   **Styling**: **Vanilla CSS (CSS Modules)** - For granular control over animations and "glassmorphism" without fighting utility overrides.
*   **State Management**: **React Context API** - To manage the "Flow State" globally across components.
*   **Data Persistence**: **IndexedDB (via idb library)** - To store journal entries and logs locally on the device (Privacy focused).

**Module Breakdown**:
1.  **`components/core`**: 
    *   `Layout.js`: Main shell with navigation.
    *   `Button.js`, `Card.js`: Reusable design system elements.
2.  **`components/flow`**:
    *   `FlowTimer.js`: The complex timer logic.
    *   `BalanceSlider.js`: Interactive UI for Challenge/Skill.
3.  **`components/journal`**:
    *   `SurpriseEntry.js`: Form for daily logging.
    *   `EnergyChart.js`: Visualization of the Energy Audit (using a library like Chart.js or simple CSS bars).
4.  **`styles`**:
    *   `globals.css`: Root variables for Colors (Neon/Dark), Typography.
    *   `animations.css`: Keyframes for the "Flow" pulses and transitions.
