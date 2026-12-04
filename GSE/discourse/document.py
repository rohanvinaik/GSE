"""The claims channel of a located utterance, as plain records.

This adapts what GSE already decides. ``propositions`` is the extraction; ``commitment``, ``polarity`` and
``claim_key`` (``GSE.symbolic.claims``) are the per-claim decisions; ``KnowledgeBase.claim`` is the bounded
derivation over strictly earlier utterances. Nothing here parses prose or decides a claim.

Each record carries the fields the voice profile contract reads (``claim`` in ``profile.schema.json``): a claim ID
``<utterance_id>:c<index>`` over every proposition the extractor returns, structural containers included, so the
same IDs line up with ``KnowledgeBase.from_trees(source_claim_ids=...)``.
"""

from __future__ import annotations

from dataclasses import asdict
from typing import Any, Callable, Mapping, Sequence

from GSE.symbolic.claims import claim_key, commitment, polarity
from GSE.symbolic.inference import KnowledgeBase
from GSE.symbolic.propositions import propositions
from GSE.symbolic.serialization import to_dict


def _relation_primitives(trace: Any) -> Callable[[str], Mapping[str, Any] | None]:
    """The selected lexical record of each token in this utterance's own reading, looked up by lemma.

    A verb the reading does not carry yields ``None``, which ``claim_key`` abstains on by name
    (``missing_relation_primitive_evidence``); no lexicon is consulted afresh.
    """
    selected: dict[str, Mapping[str, Any]] = {}
    for token in getattr(trace, "tokens", ()) or ():
        lemma, evidence = getattr(token, "lemma", None), getattr(token, "word_primitives", None)
        if isinstance(lemma, str) and isinstance(evidence, Mapping) and lemma not in selected:
            selected[lemma] = evidence
    return selected.get


def _derivation(result: Any) -> dict:
    record = {"state": result.state, "source_ids": list(result.source_ids)}
    if result.rule_chain:
        record["rule_chain"] = list(result.rule_chain)
    if getattr(result, "reason", ""):
        record["reason"] = result.reason
    return record


def claim_records(
    tree: Any,
    event: dict,
    earlier: Sequence[Any] = (),
    earlier_ids: Sequence[str] = (),
    earlier_texts: Sequence[str] = (),
    earlier_claim_ids: Sequence[Sequence[str]] = (),
    *,
    lexicon_path: str | None = None,
) -> list[dict]:
    """One record per proposition of ``tree``, in extraction order.

    ``event`` is a ``GSE.discourse.speech.encode_document_utterance_events`` utterance event; its ``trace`` supplies
    the selected primitive evidence and its ``content`` the source question evidence. ``earlier*`` are the strictly
    earlier trees, source IDs, source texts and per-tree claim IDs the derivation may use; with none, every
    derivation is ``not_entailed`` or names why it is unsupported. ``lexicon_path`` is accepted for the caller's
    interface and is not used: primitive evidence comes from the reading, not a fresh lexicon lookup.
    """
    if tree is None:
        return []
    relation = _relation_primitives(event.get("trace"))
    extracted = propositions(tree, source_text=event.get("content"))
    kb = KnowledgeBase.from_trees(
        list(earlier),
        source_texts=list(earlier_texts) if earlier_texts else None,
        source_ids=list(earlier_ids) if earlier_ids else None,
        source_claim_ids=list(earlier_claim_ids) if earlier_claim_ids else None,
        relation_primitives=relation,
    )
    records = []
    for index, proposition in enumerate(extracted):
        signed, key = polarity(proposition), claim_key(proposition, relation)
        records.append(
            {
                "id": f"{event['utterance_id']}:c{index}",
                "utterance_id": event["utterance_id"],
                "source_sentence_id": event["source_sentence_id"],
                "kind": proposition.kind,
                "status": proposition.status,
                "node": to_dict(proposition.node),
                "scopes": [
                    {
                        "mode": scope.mode,
                        "owner_kind": scope.owner_kind,
                        "field": scope.field,
                        "owner": to_dict(scope.owner),
                    }
                    for scope in proposition.scopes
                ],
                "commitment": commitment(proposition),
                "polarity": asdict(signed),
                "claim_key": {
                    "state": key.state,
                    "key": list(key.key) if key.key is not None else None,
                    "projection": key.projection,
                    "reason": key.reason,
                },
                "derivation": _derivation(kb.claim(proposition)),
            }
        )
    return records
