"""Conceptual portfolio example — not production AAW source."""

from dataclasses import dataclass
from enum import Enum


class ArtifactStatus(str, Enum):
    AI_PROPOSED = "AI_PROPOSED"
    USER_CONFIRMED = "USER_CONFIRMED"
    STALE = "STALE"


@dataclass
class Artifact:
    kind: str
    status: ArtifactStatus
    user_content: str


DEPENDENTS = {
    "REQUIREMENTS": ("SCOPE", "ACCEPTANCE_CRITERIA", "WORK_PACKET"),
    "SCOPE": ("ACCEPTANCE_CRITERIA", "WORK_PACKET"),
    "ACCEPTANCE_CRITERIA": ("WORK_PACKET",),
}


def confirm_artifact(
    artifact: Artifact,
    edited_content: str,
    artifacts_by_kind: dict[str, Artifact],
) -> None:
    """Apply a human decision and invalidate affected downstream work."""
    confirmed_content_changed = (
        artifact.status == ArtifactStatus.USER_CONFIRMED
        and artifact.user_content != edited_content
    )

    artifact.user_content = edited_content
    artifact.status = ArtifactStatus.USER_CONFIRMED

    if confirmed_content_changed:
        for dependent_kind in DEPENDENTS.get(artifact.kind, ()):
            dependent = artifacts_by_kind.get(dependent_kind)
            if dependent is not None:
                dependent.status = ArtifactStatus.STALE
