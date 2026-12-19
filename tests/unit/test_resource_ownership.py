"""Exact synthetic process identity and authority join regression."""
from dataclasses import replace
import unittest

from core.contracts.engine import ExpectedIdentity
from core.contracts.engine_ports import Deadline
from core.contracts.recipe import Result, ResultStatus
from core.resources.collection import CollectionRequest, collect_snapshot, classify_snapshot_ownership
from core.resources.freshness import ClockContext, FreshnessPolicy
from core.resources.gpu_parsers import parse_gpu_processes
from core.resources.observation import Coverage, QueryStatus, SourceKind
from core.resources.ownership import (AuthorityDisposition, AuthorityEntry, AuthoritySnapshot,
    Ownership, ProcPhase, classify_ownership, parse_proc_identity, proc_scope)
from test_resource_freshness import GPU, NS, at, req, batch, Clock, Cancel, Reader

D = "sha256:" + "a"*64
CID = "b"*64
GEN = ExpectedIdentity(D, D, D, D, "work", "owner", "gen")
POLICY = FreshnessPolicy()


def raw(ticks=9, namespace="ns", container=CID, service="service", cgroup="cg",
        generation=GEN):
    g = ("-",)*7 if generation is None else (generation.recipe_digest,
        generation.engine_digest, generation.model_manifest_digest, generation.plan_digest,
        generation.workload_id, generation.owner_id, generation.generation_id)
    return (",".join((GPU, "123", str(ticks), namespace, container, service, cgroup, *g))+"\n").encode()


class OwnershipTest(unittest.TestCase):
    def setUp(self):
        self.breq = req(SourceKind.PROC_IDENTITY, proc_scope(GPU, ProcPhase.BEFORE))
        self.greq = req(SourceKind.GPU_PROCESSES, GPU)
        self.areq = req(SourceKind.PROC_IDENTITY, proc_scope(GPU, ProcPhase.AFTER))
        self.authreq = req(SourceKind.PROC_IDENTITY, GPU+".authority", source_id="authority")
        self.bb = batch(self.breq, 0, 10, raw())
        self.gb = batch(self.greq, 10, 20, f"{GPU},123,1".encode())
        self.ab = batch(self.areq, 20, 30, raw())
        self.before = parse_proc_identity(self.bb).value
        self.gpu = parse_gpu_processes(self.gb).value
        self.after = parse_proc_identity(self.ab).value
        self.auth = AuthoritySnapshot(GPU, (AuthorityEntry(self.before.rows[0].identity,
            AuthorityDisposition.OWNED, GEN),), Coverage.COMPLETE,
            batch(self.authreq, 30, 30, b"").stamp)
        self.context = ClockContext("host", "boot", at(30))

    def classify(self, **kw):
        args = dict(gpu=self.gpu, before=self.before, after=self.after, authority=self.auth,
                    authority_request=self.authreq, context=self.context, policy=POLICY,
                    gpu_request=self.greq, before_request=self.breq, after_request=self.areq)
        args.update(kw)
        result = classify_ownership(**args)
        self.assertIs(result.status, ResultStatus.OK)
        return result.value

    def unknown(self, **kw):
        inventory = self.classify(**kw)
        self.assertIs(inventory.coverage, Coverage.PARTIAL)
        self.assertFalse(inventory.observed_empty)
        for row in inventory.workloads:
            self.assertIs(row.ownership, Ownership.UNKNOWN)
            self.assertTrue(row.protected)

    def test_exact_owned(self):
        result = self.classify()
        self.assertIs(result.coverage, Coverage.COMPLETE)
        self.assertIs(result.workloads[0].ownership, Ownership.OWNED_MATCHED)
        self.assertEqual(result.workloads[0].generation, GEN)
        self.assertEqual(result.identity_stamps, (self.before.stamp, self.after.stamp, self.auth.stamp))

    def test_explicit_external_only(self):
        before = parse_proc_identity(replace(self.bb, raw=raw(generation=None))).value
        after = parse_proc_identity(replace(self.ab, raw=raw(generation=None))).value
        authority = replace(self.auth, entries=(AuthorityEntry(before.rows[0].identity,
                            AuthorityDisposition.EXTERNAL, None),))
        result = self.classify(before=before, after=after, authority=authority)
        self.assertIs(result.workloads[0].ownership, Ownership.EXTERNAL)
        self.assertTrue(result.workloads[0].protected)
        self.unknown(before=before, after=after, authority=replace(authority, entries=()))
        self.unknown(authority=authority)

    def test_pid_reuse_and_os_fields(self):
        for change in (dict(ticks=10), dict(namespace="other"), dict(container="NONE"),
                       dict(service="else"), dict(cgroup="else")):
            with self.subTest(change=change):
                after = parse_proc_identity(replace(self.ab, raw=raw(**change))).value
                self.unknown(after=after)
                before = parse_proc_identity(replace(self.bb, raw=raw(**change))).value
                self.unknown(before=before, after=after)

    def test_generation_mismatch(self):
        for field in ("recipe_digest", "engine_digest", "model_manifest_digest", "plan_digest",
                      "workload_id", "owner_id", "generation_id"):
            alternate = replace(GEN, **{field: "sha256:"+"b"*64 if field.endswith("digest") else "other"})
            with self.subTest(field=field):
                before = parse_proc_identity(replace(self.bb, raw=raw(generation=alternate))).value
                after = parse_proc_identity(replace(self.ab, raw=raw(generation=alternate))).value
                self.unknown(before=before, after=after)

    def test_missing_partial_wrong_source(self):
        self.unknown(before=None)
        self.unknown(authority=None)
        self.unknown(after=replace(self.after, coverage=Coverage.PARTIAL))
        self.unknown(authority=replace(self.auth, coverage=Coverage.PARTIAL))
        self.unknown(authority_request=replace(self.authreq, source_id="untrusted"))
        self.unknown(gpu_request=replace(self.greq, source_id="untrusted"))
        self.unknown(after=replace(self.after, stamp=replace(self.after.stamp, provider_version="v2")))

    def test_stale_and_bracket(self):
        self.unknown(context=ClockContext("host", "boot", at(5*NS+31)))
        self.unknown(context=ClockContext("host", "newboot", at(30)))
        self.unknown(before=replace(self.before, stamp=replace(self.before.stamp, finished=at(11))))
        self.unknown(after=replace(self.after, stamp=replace(self.after.stamp, started=at(19))))

    def test_complete_empty_only(self):
        gpu = parse_gpu_processes(replace(self.gb, raw=b"")).value
        self.assertTrue(self.classify(gpu=gpu).observed_empty)
        self.unknown(gpu=gpu, before=None)
        self.unknown(gpu=replace(gpu, coverage=Coverage.PARTIAL))

    def test_proc_rejects_malformed_duplicate_unbound(self):
        for value in (raw()+raw(), raw(container="abcd"), raw(ticks=0), raw()+b"\xeb",
                      raw().replace(b",gen", b",-"), raw().replace(b",ns,", b",UNKNOWN,")):
            with self.subTest(value=value):
                self.assertIs(parse_proc_identity(replace(self.bb, raw=value)).status, ResultStatus.INVALID)
        missing = replace(self.bb, raw=None, query_status=QueryStatus.FAILED, coverage=Coverage.UNAVAILABLE)
        self.assertIs(parse_proc_identity(missing).status, ResultStatus.FAILED)

    def test_full_collection_join(self):
        clock = Clock()
        reader = Reader(clock, [(Result(ResultStatus.OK, x), 10) for x in (self.bb, self.gb,self.ab)])
        result = collect_snapshot(CollectionRequest("snap", (self.breq,self.greq,self.areq)), reader,
                                  clock, POLICY, Deadline("clock", 0, 5*NS), Cancel())
        self.assertIs(result.status, ResultStatus.OK)
        self.assertIs(result.value.coverage, Coverage.COMPLETE)
        joined = classify_snapshot_ownership(result.value, GPU, self.auth, self.authreq, self.context, POLICY)
        self.assertIs(joined.value.workloads[0].ownership, Ownership.OWNED_MATCHED)
        blocked = classify_snapshot_ownership(result.value, GPU, self.auth, self.authreq,
                                             ClockContext("host", "boot", at(5*NS+31)), POLICY)
        self.assertIs(blocked.status, ResultStatus.STALE)
