# Design Guidelines

These guidelines are the shared design baseline for web and phone application work in this project. They give the requirement-writing workflow and implementation agent consistent, testable defaults without choosing a brand identity, visual theme, or technology stack in advance.

## How to apply these guidelines

- **MUST** describes a project requirement. Treat it as an acceptance requirement unless a more specific approved product requirement says otherwise.
- **SHOULD** describes the preferred practice. Depart from it when the product needs a different behavior and record the reason in the build brief.
- **MAY** describes an optional approach.
- Use the product's existing design system and component patterns when present. If none exists, create a small set of reusable design tokens and components before scattering one-off styles.
- Do not invent a logo, brand colors, typography, content, or interaction model when the requirements do not specify them. Record consequential assumptions and open questions in the brief.
- A screen or visual reference is evidence of intent, not permission to copy inaccessible behavior. Preserve its purpose while meeting the accessibility and platform guidance below.

## Standards and platform guidance

1. **Accessibility target:** design web interfaces to WCAG 2.2 Level AA. Use its testable success criteria as the shared accessibility baseline when designing phone interfaces, then apply the platform's native accessibility APIs and guidance as well. WCAG is a web-content standard; a native app also needs platform-specific implementation and evaluation.
2. **iOS and iPadOS:** follow Apple Human Interface Guidelines for familiar navigation, controls, layout, accessibility, safe areas, and system behaviors.
3. **Android:** follow Android and Material guidance for familiar navigation, controls, layout, and accessibility. Use the platform components where practical.
4. **Spec Kit:** Spec Kit is a spec-driven development toolkit with processes and templates. It is useful for documenting user needs, testable requirements, acceptance scenarios, and success criteria. It is not a UI design system or an accessibility standard. Keep the product's design rules here; have each build brief state which rules apply to its feature.

If web, iOS, and Android requirements conflict, preserve the user's goal and accessibility, then prefer the convention of the platform being used. Record any exception in the brief so it can be reviewed.

## Layout and responsive behavior

- MUST support the stated device sizes and orientations. If none are specified, design phone-first and adapt the same core tasks to wider phone, tablet, and desktop widths where the product supports them.
- MUST reflow ordinary web content without loss of information or functionality at a 320 CSS-pixel viewport width, and at 200% text resize. Content that inherently needs a two-dimensional layout, such as a data table or map, may use a clearly scoped exception with an accessible alternative where appropriate.
- SHOULD choose breakpoints when the content or layout needs them, rather than targeting a list of named devices.
- SHOULD let content determine component height. Text must wrap or grow; do not clip, overlap, or hide essential controls when language, text size, or window size changes.
- MUST account for notches, system bars, keyboards, and other system UI. On Apple platforms, respect safe areas; on other platforms, use their equivalent inset and window guidance.
- SHOULD use a readable line length and a clear hierarchy of page title, section headings, body text, and supporting labels. Do not use color or size alone to communicate structure.
- Keep primary actions easy to find. On phones, avoid forcing important actions into distant corners or crowded toolbars; use the native navigation pattern for the platform.

## Accessibility and interaction

- MUST provide a text alternative or accessible name for meaningful images and controls. Decorative imagery should not create redundant screen-reader output.
- MUST use semantic web elements and native platform controls when they provide the needed behavior. Custom controls must expose an accurate role, name, value, state, and actions to assistive technology.
- MUST make every web task operable with a keyboard, show a visible focus indicator, keep focus order logical, and ensure focused content is not hidden by sticky headers, dialogs, or overlays.
- MUST communicate meaning with more than color alone. Provide labels, icons with accessible names, patterns, or text where needed.
- MUST meet WCAG 2.2 AA contrast: at least 4.5:1 for normal text and 3:1 for large text; visual information needed to identify controls, states, and meaningful graphics needs at least 3:1 contrast against adjacent colors where WCAG requires it.
- MUST meet WCAG 2.2 AA's target-size criterion for web controls (24 by 24 CSS pixels or a documented exception). Treat this as a minimum, not the preferred phone target. For native touch interfaces, SHOULD use comfortable platform-sized targets: Apple recommends 44 by 44 points on iOS/iPadOS; Android recommends at least 48 by 48 dp. Leave enough space between adjacent controls to prevent accidental activation.
- MUST support zoom or text enlargement without hiding content or making tasks unusable. Native phone interfaces SHOULD respond to the user's system text-size setting (for example, Dynamic Type on Apple platforms and font scaling on Android).
- SHOULD respect reduced-motion settings. Motion must not be the only way to convey a state or instruction; avoid unnecessary animation and flashing.
- MUST provide captions or equivalent text for prerecorded audio/video when the media conveys information. Provide transcripts or other alternatives when needed for the task.
- SHOULD support screen readers and switch or voice access by exposing meaningful labels, sensible grouping, and a logical reading and focus order.

## Forms, feedback, and system states

- Every input MUST have a persistent visible label or an equivalent accessible name. Placeholder text alone is not a label.
- State input requirements and formats before errors occur where practical. When validation fails, identify the field, explain how to correct it, associate the message with that field, and preserve valid user input.
- For asynchronous actions, give timely feedback and expose important status changes to assistive technology. Prevent accidental duplicate submissions where an operation is not safely repeatable.
- For each important screen or flow, specify relevant loading, empty, success, error, disabled, permission-denied, and offline states. Include retry or recovery guidance when recovery is possible. Do not show a blank area where a useful state message is needed.
- Confirm destructive or difficult-to-reverse actions and explain what will happen. Offer undo or recovery when reasonable.
- Use concise, plain-language labels that describe the action (for example, “Save changes” rather than “OK” when that is the actual action). Keep navigation names and action labels consistent across the product.

## Platform fit

- Phone applications MUST respect expected system navigation, back behavior, keyboard appearance, safe insets, permission prompts, and accessibility settings. Do not create a custom gesture as the only way to complete an important action.
- iOS interfaces SHOULD use Apple conventions for navigation, controls, Dynamic Type, VoiceOver, and safe-area layout. Android interfaces SHOULD use Android conventions for navigation, controls, TalkBack, font scaling, and touch targets.
- A web application MUST work with browser zoom, keyboard interaction, semantic navigation, and the browser's expected link and form behavior. Avoid making a web control look interactive if it is not operable.
- A shared brand can span platforms, but platform-specific controls may differ when needed to feel familiar and remain accessible.

## Design tokens and consistency

- Define repeated color, typography, spacing, radius, elevation, and motion values as named tokens when the project has a design system. Reuse them rather than introducing near-duplicates.
- Use color tokens with accessible foreground/background combinations for text, controls, focus, errors, warnings, and success states. Do not rely on color names or hard-coded values as a substitute for checking contrast.
- Reuse components for repeated patterns, but do not force unrelated interactions into one generic component merely to reduce code.
- Keep visual hierarchy, spacing, alignment, and control behavior consistent across related screens. Document intentional exceptions in the brief.

## Requirements and review checklist

Each build brief should identify the supported surfaces (web, iOS, Android, or a stated subset), main user flows, visual references, brand constraints, and any known exceptions. Acceptance criteria should be observable and traceable to a requirement. Where a platform or screen is out of scope, say so explicitly.

For each implemented flow, review:

- [ ] The primary task is clear and works at the supported narrow and wide layouts.
- [ ] Content remains available at 200% web text resize and when native text scaling is increased.
- [ ] Keyboard users can reach and operate controls; focus is visible and not obscured.
- [ ] Screen-reader names, roles, states, and reading order make sense.
- [ ] Text and necessary non-text UI contrast meet the stated target.
- [ ] Touch targets and spacing follow the relevant platform guidance.
- [ ] Loading, empty, success, and relevant failure/recovery states are designed.
- [ ] The flow respects platform navigation, system insets, and reduced-motion preferences.
- [ ] Each acceptance criterion is checked against the implemented behavior, not inferred from appearance alone.

Automated accessibility checks can catch some issues, but they do not replace keyboard, screen-reader, text-scaling, and human review.

## References

- [W3C Web Content Accessibility Guidelines (WCAG) 2.2](https://www.w3.org/TR/WCAG22/) — normative web accessibility success criteria, including contrast, reflow, resize, focus, and target size.
- [Apple Human Interface Guidelines: Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility/) — Apple platform accessibility practices and control target guidance.
- [Apple Human Interface Guidelines: Layout](https://developer.apple.com/design/human-interface-guidelines/layout/) — adaptive layout, safe areas, and Dynamic Type.
- [Android Developers: Make apps more accessible](https://developer.android.com/guide/topics/ui/accessibility/views/apps-views) — Android accessibility practices, including 48 dp touch targets.
- [GitHub Spec Kit](https://github.com/github/spec-kit) — a spec-driven development toolkit with reusable processes and templates; useful for structuring requirements, not a visual design standard.
