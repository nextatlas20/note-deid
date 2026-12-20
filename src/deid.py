"""HIPAA surrogate generation and span-level de-identification scoring."""

PHI_TYPES = ("NAME", "DATE", "ID", "LOCATION", "CONTACT")


def spans_to_mask(text: str, spans: list) -> str:
    masked = text
    for span in sorted(spans, key=lambda s: s["start"], reverse=True):
        masked = masked[: span["start"]] + f"[{span['label']}]" + masked[span["end"] :]
    return masked
