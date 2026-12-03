"""Structured handoff from requirement preparation to the build workflow.

Design references:
* GitHub Spec Kit's spec template uses prioritized user stories, Given/When/Then
  acceptance scenarios, functional requirements, edge cases, success criteria,
  and assumptions: https://github.com/github/spec-kit/blob/main/templates/spec-template.md
* Spec Kit's specify prompt emphasizes testable requirements, measurable outcomes,
  documented assumptions, and a small number of important clarifications:
  https://github.com/github/spec-kit/blob/main/templates/commands/specify.md
* LangChain's Ollama integration can produce and validate Pydantic structured
  output: https://reference.langchain.com/python/langchain-ollama/chat_models/ChatOllama/with_structured_output

When used for retrieval-augmented generation, the caller should pass source IDs
alongside the retrieved excerpts and verify every emitted source_id against the
retrieved set. A skill reference identifies a skill for the build workflow to
load in full; a retrieved excerpt is not a substitute for the full skill file.
"""

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator


class BriefModel(BaseModel):
    """Shared strict settings for model-generated brief data."""

    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)


class SourceReference(BriefModel):
    """A retrieved project document that informed the brief."""

    source_id: str = Field(
        description="Exact source ID supplied with retrieved context, such as DOC-001."
    )
    title: str = Field(description="Source document title as supplied by the caller.")
    path: str = Field(
        description="Repository-relative path or stable URI supplied by the caller."
    )


class AcceptanceCriterion(BriefModel):
    """One observable check that the completed frontend must satisfy."""

    id: str = Field(pattern=r"^AC-\d{3,}$", description="Stable ID, for example AC-001.")
    given: str = Field(description="Relevant starting state, written so it can be checked.")
    when: str = Field(description="User action or event that triggers the behavior.")
    then: str = Field(description="Observable expected result; avoid subjective wording.")
    verification_methods: list[
        Literal["browser_automation", "visual_review", "accessibility_check", "manual_review"]
    ] = Field(
        min_length=1,
        description="How the build workflow should verify this criterion.",
    )
    requirement_ids: list[str] = Field(
        min_length=1,
        description="Functional requirement IDs this criterion verifies, e.g. FR-001.",
    )
    source_ids: list[str] = Field(
        default_factory=list,
        description="Retrieved source IDs supporting this criterion; use only supplied IDs.",
    )


class SuccessCriterion(BriefModel):
    """A measurable user outcome for the finished application."""

    id: str = Field(pattern=r"^SC-\d{3,}$", description="Stable ID, for example SC-001.")
    outcome: str = Field(
        min_length=1,
        description="A user-facing result, stated without prescribing implementation.",
    )
    measure: str = Field(
        min_length=1,
        description="How the build workflow or reviewer can determine whether it was met.",
    )
    source_ids: list[str] = Field(
        default_factory=list,
        description="Retrieved source IDs supporting this outcome; use only supplied IDs.",
    )


class FunctionalRequirement(BriefModel):
    """A user-visible capability, phrased independently of implementation details."""

    id: str = Field(pattern=r"^FR-\d{3,}$", description="Stable ID, for example FR-001.")
    statement: str = Field(
        min_length=1,
        description="A specific, unambiguous, testable capability the frontend must provide.",
    )
    priority: Literal["P1", "P2", "P3"] = Field(
        description="P1 is essential for the first usable version; P2/P3 are lower priority."
    )
    acceptance_criterion_ids: list[str] = Field(
        min_length=1,
        description="Acceptance criterion IDs that verify this requirement.",
    )
    source_ids: list[str] = Field(
        default_factory=list,
        description="Retrieved source IDs supporting this requirement; use only supplied IDs.",
    )


class UserStory(BriefModel):
    """A user goal that groups related requirements and checks."""

    id: str = Field(pattern=r"^US-\d{3,}$", description="Stable ID, for example US-001.")
    title: str = Field(min_length=1)
    priority: Literal["P1", "P2", "P3"]
    story: str = Field(
        description="Use the form: As a [user], I want [goal], so that [benefit]."
    )
    requirement_ids: list[str] = Field(
        min_length=1,
        description="Functional requirement IDs covered by this story.",
    )


class DesignGuideline(BriefModel):
    """A retrieved visual, interaction, accessibility, or content rule."""

    id: str = Field(pattern=r"^DG-\d{3,}$", description="Stable ID, for example DG-001.")
    instruction: str = Field(
        min_length=1,
        description="Concrete guidance to follow in the generated website.",
    )
    applies_to: list[str] = Field(
        default_factory=list,
        description="Relevant pages, components, or interaction states.",
    )
    source_ids: list[str] = Field(
        min_length=1,
        description="Retrieved source IDs supporting this guideline; use only supplied IDs.",
    )


class SkillReference(BriefModel):
    """A skill the build workflow should load and apply."""

    name: str = Field(min_length=1, description="Exact skill name from the available skills.")
    path: str = Field(
        min_length=1,
        description="Exact skill file path or URI that the build workflow can load.",
    )
    reason: str = Field(
        min_length=1,
        description="Why this skill applies to the requested frontend work.",
    )
    source_ids: list[str] = Field(
        default_factory=list,
        description="Retrieved source IDs that led to this skill selection.",
    )


class ClarificationQuestion(BriefModel):
    """A decision that blocks a reliable brief and needs the user's answer."""

    question: str = Field(min_length=1)
    why_blocking: str = Field(
        min_length=1,
        description="Explain the material impact of choosing one interpretation over another.",
    )
    options: list[str] = Field(
        default_factory=list,
        max_length=4,
        description="Short suggested answers, with room for a custom answer from the user.",
    )


class BuildBrief(BriefModel):
    """Validated, source-grounded specification consumed by the build workflow."""

    title: str = Field(min_length=1)
    summary: str = Field(
        min_length=1,
        description="The requested application and the main user value it should provide.",
    )
    target_users: list[str] = Field(min_length=1)
    user_stories: list[UserStory] = Field(min_length=1)
    functional_requirements: list[FunctionalRequirement] = Field(min_length=1)
    acceptance_criteria: list[AcceptanceCriterion] = Field(min_length=1)
    success_criteria: list[SuccessCriterion] = Field(default_factory=list)
    design_guidelines: list[DesignGuideline] = Field(default_factory=list)
    skills_to_apply: list[SkillReference] = Field(
        default_factory=list,
        description="The build workflow must load these skill files in full before implementation.",
    )
    technical_constraints: list[str] = Field(
        default_factory=list,
        description="Explicit project constraints from the user or retrieved project docs.",
    )
    edge_cases: list[str] = Field(default_factory=list)
    assumptions: list[str] = Field(
        default_factory=list,
        description="Reasonable defaults made where the input did not specify a detail.",
    )
    blocking_questions: list[ClarificationQuestion] = Field(
        default_factory=list,
        max_length=3,
        description="Only critical unresolved questions; the caller should pause the build if any remain.",
    )
    source_references: list[SourceReference] = Field(
        default_factory=list,
        description="References copied from the retrieved context, never invented by the model.",
    )

    @model_validator(mode="after")
    def validate_traceability(self) -> "BuildBrief":
        """Ensure IDs and source references form a usable handoff."""

        requirements = {item.id for item in self.functional_requirements}
        criteria = {item.id for item in self.acceptance_criteria}
        success_criteria = {item.id for item in self.success_criteria}
        stories = {item.id for item in self.user_stories}
        sources = {item.source_id for item in self.source_references}

        if len(requirements) != len(self.functional_requirements):
            raise ValueError("Functional requirement IDs must be unique.")
        if len(criteria) != len(self.acceptance_criteria):
            raise ValueError("Acceptance criterion IDs must be unique.")
        if len(success_criteria) != len(self.success_criteria):
            raise ValueError("Success criterion IDs must be unique.")
        if len(stories) != len(self.user_stories):
            raise ValueError("User story IDs must be unique.")
        if len(sources) != len(self.source_references):
            raise ValueError("Source IDs must be unique.")

        for requirement in self.functional_requirements:
            missing = set(requirement.acceptance_criterion_ids) - criteria
            if missing:
                raise ValueError(
                    f"{requirement.id} references unknown acceptance criteria: {sorted(missing)}"
                )
            missing_sources = set(requirement.source_ids) - sources
            if missing_sources:
                raise ValueError(
                    f"{requirement.id} references unknown sources: {sorted(missing_sources)}"
                )

        for criterion in self.acceptance_criteria:
            missing = set(criterion.requirement_ids) - requirements
            if missing:
                raise ValueError(
                    f"{criterion.id} references unknown requirements: {sorted(missing)}"
                )
            missing_sources = set(criterion.source_ids) - sources
            if missing_sources:
                raise ValueError(
                    f"{criterion.id} references unknown sources: {sorted(missing_sources)}"
                )

        for story in self.user_stories:
            missing = set(story.requirement_ids) - requirements
            if missing:
                raise ValueError(
                    f"{story.id} references unknown requirements: {sorted(missing)}"
                )

        for guideline in self.design_guidelines:
            missing_sources = set(guideline.source_ids) - sources
            if missing_sources:
                raise ValueError(
                    f"{guideline.id} references unknown sources: {sorted(missing_sources)}"
                )

        for success_criterion in self.success_criteria:
            missing_sources = set(success_criterion.source_ids) - sources
            if missing_sources:
                raise ValueError(
                    f"{success_criterion.id} references unknown sources: {sorted(missing_sources)}"
                )

        for skill in self.skills_to_apply:
            missing_sources = set(skill.source_ids) - sources
            if missing_sources:
                raise ValueError(
                    f"Skill {skill.name!r} references unknown sources: {sorted(missing_sources)}"
                )

        return self
