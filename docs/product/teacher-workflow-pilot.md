# Teacher workflow pilot — prototype scope

**Status:** Approved working scope for the first clickable prototype  
**Date:** 1 December 2026  
**Branch:** `feature/teacher-workflow-pilot`  
**Pilot user:** One private mathematics teacher  
**Pilot learner:** One anonymised learner profile (Elev 5)  
**Purpose:** Test whether a lightweight workflow improves lesson preparation, in-lesson teaching and continuity between lessons.

## 1. Product hypothesis

The teacher's recurring problem is not a lack of exercises. It is the effort required to select suitable tasks, teach from them, capture what happened, and turn those observations into a better next lesson.

The prototype should make this loop tangible:

**Plan → Teach → Record → Understand → Follow up**

It is a teacher tool with a focused student-facing task view, not a student learning platform.

## 2. The smallest useful workflow

### Before the lesson
1. Open the learner profile.
2. See the current learning goals and the most recent observations.
3. Select tasks from the existing, curated task bank.
4. Arrange the tasks in a lesson sequence.

### During the lesson
1. Open one task in student view.
2. Keep the answer key and teacher notes hidden from the student view.
3. After the attempt, record one outcome:
   - Independent
   - Solved with hint
   - Needed explanation
   - Not mastered yet
4. Optionally add a short note about the specific error, strategy or misconception.
5. Move to the next task without navigating away from the lesson.

### After the lesson
1. Review the task outcomes and notes.
2. See a concise summary of strengths and topics needing follow-up.
3. Select follow-up tasks or write a homework recommendation.
4. Preserve the session record for the next lesson.

## 3. Prototype screens

### A. Learner overview
- An anonymised learner label.
- Subject/course and current chapter range.
- Current learning goals.
- Recent lesson summary.
- Follow-up topics.

### B. Lesson workspace (teacher view)
- Ordered task list with stable task IDs.
- Current task and progress through the lesson.
- Student display mode.
- Teacher-only solution/notes panel.
- Four outcome controls and a short observation field.

### C. Student display
- Only the selected task and its sub-questions.
- No answer key, teacher notes, learner history or outcome controls.
- Simple next-task navigation controlled by the teacher.

### D. Lesson summary
- Outcomes by task.
- Teacher observations.
- Topics to revisit.
- Homework / next-step recommendations.

## 4. Data concepts

The prototype should model these concepts without building a backend:

- **Learner:** pseudonymous profile used for the pilot.
- **Task:** stable ID, source reference, topic, student prompt and teacher-only solution.
- **Lesson:** date, learner, selected tasks and sequence.
- **Attempt:** one learner's work on one task during one lesson.
- **Outcome:** independent / hint / explanation / not mastered.
- **Observation:** short teacher note linked to an attempt.
- **Follow-up:** topic or task recommended for the next lesson.

Do not duplicate the authoritative task content from the book repositories. Use task IDs and source references wherever possible.

## 5. Explicit non-goals for this pilot

Do not build:
- Authentication, roles or multi-teacher support.
- A database, cloud sync or production student records.
- AI-generated exercises or automatic AI assessment.
- OCR / handwriting analysis.
- Automatic grading.
- Payments, subscriptions or school administration.
- A full content editor or replacement for the book repositories.
- A general adaptive learning engine.

The prototype should use synthetic/anonymised sample data only. Do not enter real student names or sensitive personal information.

## 6. Interaction and quality requirements

- Teacher can move through the lesson with minimal clicks.
- Student view must not expose solutions or teacher notes.
- Every task has a stable ID that can be matched to the book/task bank.
- Teacher can record an outcome in one action and add a note if useful.
- Teacher can correct an outcome before ending the lesson.
- Lesson summary is derived from recorded outcomes, not invented by the interface.
- Empty, incomplete and reset states are handled clearly.
- The prototype must work at the screen size used during tutoring.
- No content in the existing book repositories is regenerated or modified by this prototype.

## 7. Acceptance test for Sunday 6 December

The pilot is useful enough to continue if the teacher can:

1. Open the anonymised learner profile and understand what needs attention.
2. Prepare a short lesson from existing task IDs.
3. Show a task to the learner without exposing the solution.
4. Record the learner's outcome and a brief observation in a few seconds.
5. Move through at least three tasks without losing context.
6. Review an accurate session summary.
7. Identify a concrete next step for the next lesson.

The test is about workflow friction and continuity, not visual polish or technical scale.

## 8. Development sequence

1. Build the static, interactive prototype with synthetic data.
2. Test the complete lesson loop manually.
3. Compare the workflow with the actual tutoring session.
4. Record friction and missing information.
5. Only then decide what deserves persistence, a backend, integrations or AI.

## 9. Decision rule

If the teacher does not naturally use the outcome and observation controls during a real lesson, do not add more analytics. Simplify the workflow first.

If the session summary does not improve the next lesson, the core value proposition has not yet been demonstrated.
