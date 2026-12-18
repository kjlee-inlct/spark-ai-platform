"""Independent toy format. No vendor format, parser, reader or executable."""
from core.contracts.artifact_formats import FormatHandler, FormatIssue, MetadataRule
from core.contracts.identity import ArtifactDescriptor, ComponentManifest

FORMAT = "synthetic-sglang-v1"
INDEX_PATH = "fixture.index"
WEIGHTS_PATH = "weights.fixture"
INDEX_LIMIT = 128
# Not a vendor header: a tiny, self-authored, exact index grammar.
INDEX_PREFIX = b"synthetic-sglang-index-v1\n"


def manifest_check(component: ComponentManifest) -> FormatIssue | None:
    entries = {a.role: a for a in component.artifacts}
    if (component.scope != "model" or component.format != FORMAT
            or len(component.artifacts) != 2 or set(entries) != {"index", "weights"}
            or entries["index"].path != INDEX_PATH
            or not 0 < entries["index"].size_bytes <= INDEX_LIMIT
            or entries["weights"].path != WEIGHTS_PATH
            or entries["weights"].size_bytes == 0):
        return FormatIssue.FORMAT_MANIFEST_INVALID
    return None


def index_check(raw: bytes, component: ComponentManifest,
                descriptor: ArtifactDescriptor) -> FormatIssue | None:
    if manifest_check(component) is not None or descriptor.role != "index":
        return FormatIssue.FORMAT_METADATA_INVALID
    members = tuple(a.path for a in component.artifacts if a.role == "weights")
    expected = INDEX_PREFIX + members[0].encode("ascii") + b"\n"
    return None if raw == expected else FormatIssue.FORMAT_METADATA_INVALID


HANDLER = FormatHandler("model", FORMAT, frozenset({"index", "weights"}), manifest_check,
                        (MetadataRule("index", INDEX_LIMIT, index_check),))
