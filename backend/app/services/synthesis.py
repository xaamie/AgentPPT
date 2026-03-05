from app.schemas import Claim, SpanRef, Theme, SynthesisResponse


def synthesize(project_id: str, source_count: int) -> SynthesisResponse:
    themes = [
        Theme(
            name="Operational bottlenecks concentrate in onboarding",
            summary="Multiple sources indicate onboarding delays as the strongest drag on delivery speed.",
            confidence=0.83,
            claims=[
                Claim(
                    text="Onboarding cycle-time is 2.1x target in current quarter.",
                    citations=[
                        SpanRef(source_id="demo-source-1", page_range="4-5", quote="Onboarding exceeds target by 110%")
                    ],
                )
            ],
        ),
        Theme(
            name="High variability across regions drives inconsistent outcomes",
            summary="Regional process variation creates uneven KPIs and customer experience.",
            confidence=0.78,
        ),
        Theme(
            name="Automation opportunities are clear but under-prioritized",
            summary="Low-complexity automation opportunities appear repeatedly across teams.",
            confidence=0.74,
        ),
    ]
    contradictions = [
        "Leadership survey reports adequate staffing while team retrospectives cite chronic understaffing."
    ]
    open_questions = [
        f"Validate whether findings hold across all {source_count} sources with stricter confidence threshold."
    ]
    return SynthesisResponse(
        project_id=project_id,
        themes=themes,
        contradictions=contradictions,
        open_questions=open_questions,
    )
