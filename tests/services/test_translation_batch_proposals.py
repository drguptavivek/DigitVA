"""Tests for OpenAI Batch API proposal pre-population (digitva-gqp5t)."""

import json
import tempfile
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from app import db
from app.models.map_translation_reviews import SCOPE_INSTRUMENT, MapTranslationProposal
from app.models.mas_instrument_locales import (
    LIFECYCLE_APPROVED,
    SOURCE_IMPORTED,
    MapInstrumentTranslations,
)
from app.services import translation_batch_proposals as batch_svc
from app.services import translator_workbench_service as wb_svc
from app.services import ui_string_service as ui_svc
from tests.base import BaseTestCase
from tests.routes.test_instrument_translations_api import INSTRUMENT, _locale, _string
from tests.ui_string_fixtures import EN, HI, write_export


class _FakeHttpResp:
    def __init__(self, status_code: int, payload=None, text: str = ""):
        self.status_code = status_code
        self._payload = payload
        self.text = text

    def json(self):
        return self._payload


class TranslationBatchProposalsTests(BaseTestCase):
    def setUp(self):
        super().setUp()
        self._old_dist = self.app.config.get("EXPO_CLIENT_DIST")
        self._tempdir = tempfile.TemporaryDirectory()
        self.app.config["EXPO_CLIENT_DIST"] = self._tempdir.name
        en_many = {**EN, **{f"homeExtra{i}": f"Home label {i}" for i in range(30)}}
        write_export(Path(self._tempdir.name), {"en": en_many, "hi": HI, "ta": {"navCoding": "குறியீடு"}})
        ui_svc._pack_cache.clear()
        ui_svc._bundle_cache.clear()
        ui_svc.set_ui_language("ta", "தமிழ்", "ta-IN", "ltr", False, self.base_admin_user.user_id)
        _locale("ta", active=True, version=1, name="Tamil", lifecycle_state=LIFECYCLE_APPROVED)
        _string("ta", "Id10009", "(Id10009) ஒப்புதல்", field="label", source=SOURCE_IMPORTED)
        _string("ta", "Id10010", "(Id10010) பெயர்", field="label", source=SOURCE_IMPORTED)
        db.session.commit()

    def tearDown(self):
        if self._old_dist is None:
            self.app.config.pop("EXPO_CLIENT_DIST", None)
        else:
            self.app.config["EXPO_CLIENT_DIST"] = self._old_dist
        self._tempdir.cleanup()
        ui_svc._bundle_cache.clear()
        super().tearDown()

    def test_build_requests_deduplicates_shared_choices_and_chunks_ui_screens(self):
        jsonl_inst, manifest_inst, stats_inst = batch_svc.build_openai_batch_requests(
            INSTRUMENT, "ta", scope="instrument"
        )
        self.assertGreater(stats_inst["request_count"], 100)
        # YES_NO_DK_REF options appear in fanout across many questions, not requested 200+ times
        self.assertIn("choice:YES_NO_DK_REF/yes:label", manifest_inst["fanout"])
        yes_targets = manifest_inst["fanout"]["choice:YES_NO_DK_REF/yes:label"]
        self.assertGreater(len(yes_targets), 50)
        yes_requests = sum(
            1
            for req in manifest_inst["requests"].values()
            if any(f["field_key"] == "choice:YES_NO_DK_REF/yes:label" for f in req["fields"])
        )
        self.assertEqual(yes_requests, 1)

        first_obj = json.loads(jsonl_inst[0])
        self.assertEqual(first_obj["url"], "/v1/chat/completions")
        self.assertEqual(first_obj["body"]["model"], "gpt-6.2-sol")

        # UI scope chunks screens >25 items into multiple batch requests
        jsonl_ui, manifest_ui, stats_ui = batch_svc.build_openai_batch_requests(
            INSTRUMENT, "ta", scope="ui_screens"
        )
        self.assertGreater(stats_ui["request_count"], 1)
        home_chunks = [cid for cid in manifest_ui["requests"] if cid.startswith("ui_home_welcome_")]
        self.assertGreaterEqual(len(home_chunks), 2)
        for cid in home_chunks:
            self.assertLessEqual(len(manifest_ui["requests"][cid]["fields"]), 25)

    def test_submit_dry_run_and_completed_import_populates_workbench_and_skips_cached(self):
        old_o = self.app.config.get("OPENAI_API_KEY", "")
        self.addCleanup(self.app.config.__setitem__, "OPENAI_API_KEY", old_o)
        self.app.config["OPENAI_API_KEY"] = "test-openai-key"

        with tempfile.TemporaryDirectory() as outdir:
            dry = batch_svc.submit_openai_batch(
                INSTRUMENT, "ta", scope="instrument", dry_run=True, out_dir=outdir
            )
            self.assertFalse(dry["submitted"])
            self.assertEqual(list(Path(outdir).iterdir()), [])

            # Pick two specific requests from manifest (Id10010 + YES_NO_DK_REF first owner Id10009)
            _, full_manifest, _ = batch_svc.build_openai_batch_requests(INSTRUMENT, "ta", scope="instrument")
            cid_10010 = next(
                cid for cid, m in full_manifest["requests"].items()
                if any(f["item_key"] == "Id10010" for f in m["fields"])
            )
            cid_yes = next(
                cid for cid, m in full_manifest["requests"].items()
                if any(f["field_key"] == "choice:YES_NO_DK_REF/yes:label" for f in m["fields"])
            )

            fields_10010 = full_manifest["requests"][cid_10010]["fields"]
            # First field valid Tamil; second field (constraint_message) invalid mixed Devanagari -> rejected
            reply_10010 = [
                "(Id10010) நேர்காணல் செய்பவரின் பெயர்" if i == 0 else "अवैध देवनागरी पाठ"
                for i in range(len(fields_10010))
            ]

            fields_yes = full_manifest["requests"][cid_yes]["fields"]
            reply_yes = [
                "ஆம்" if f["field_key"] == "choice:YES_NO_DK_REF/yes:label" else "(Id10009) ஒப்புதல் வாக்குமூலம்"
                for f in fields_yes
            ]

            fake_client = mock.MagicMock()
            fake_client.__enter__.return_value = fake_client
            fake_client.post.side_effect = [
                _FakeHttpResp(200, {"id": "file_batch_in_1"}),
                _FakeHttpResp(200, {"id": "batch_sol_123", "status": "validating"}),
            ]

            with mock.patch("app.services.translation_batch_proposals._openai_client", return_value=fake_client):
                sub = batch_svc.submit_openai_batch(
                    INSTRUMENT,
                    "ta",
                    scope="instrument",
                    model="gpt-6.2-sol",
                    out_dir=outdir,
                )
            self.assertTrue(sub["submitted"])
            self.assertEqual(sub["batch_id"], "batch_sol_123")
            self.assertTrue(Path(sub["manifest_path"]).is_file())

            # 1. Poll while in_progress -> imported=False
            fake_client.get.return_value = _FakeHttpResp(
                200, {"id": "batch_sol_123", "status": "in_progress", "request_counts": {"completed": 1}}
            )
            with mock.patch("app.services.translation_batch_proposals._openai_client", return_value=fake_client):
                pending_res = batch_svc.import_openai_batch("batch_sol_123", out_dir=outdir)
            self.assertFalse(pending_res["imported"])
            self.assertEqual(pending_res["status"], "in_progress")

            # 2. Poll when completed -> imports valid Tamil + fans out YES_NO_DK_REF + rejects Devanagari
            out_jsonl = "\n".join([
                json.dumps({
                    "custom_id": cid_10010,
                    "response": {
                        "status_code": 200,
                        "body": {
                            "usage": {"prompt_tokens": 1000, "completion_tokens": 120, "prompt_tokens_details": {"cached_tokens": 200}},
                            "choices": [{"message": {"content": json.dumps(reply_10010, ensure_ascii=False)}}],
                        },
                    },
                }),
                json.dumps({
                    "custom_id": cid_yes,
                    "response": {
                        "status_code": 200,
                        "body": {
                            "usage": {"prompt_tokens": 1100, "completion_tokens": 150, "prompt_tokens_details": {"cached_tokens": 300}},
                            "choices": [{"message": {"content": "```json\n" + json.dumps(reply_yes, ensure_ascii=False) + "\n```"}}],
                        },
                    },
                }),
            ])
            fake_client.get.side_effect = [
                _FakeHttpResp(200, {"id": "batch_sol_123", "status": "completed", "output_file_id": "file_batch_out_1"}),
                _FakeHttpResp(200, text=out_jsonl),
            ]
            with mock.patch("app.services.translation_batch_proposals._openai_client", return_value=fake_client):
                imp = batch_svc.import_openai_batch(
                    "batch_sol_123", out_dir=outdir, actor_id=self.base_admin_user.user_id
                )

            self.assertTrue(imp["imported"])
            self.assertEqual(imp["requests_ok"], 2)
            self.assertGreaterEqual(imp["proposals_saved"], 50)  # fanned out YES_NO_DK_REF across questions
            self.assertGreaterEqual(imp["proposals_rejected"], 1)  # Devanagari rejected
            self.assertEqual(imp["prompt_tokens"], 2100)
            self.assertEqual(imp["cached_tokens"], 500)
            self.assertGreater(imp["actual_cost_usd"], 0)

            # Live translation row was NOT overwritten
            stored = db.session.get(MapInstrumentTranslations, (INSTRUMENT, "ta", "question", "Id10010", "label"))
            self.assertEqual(stored.text, "(Id10010) பெயர்")

            # Proposal surfaces in workbench item under GPT badge!
            item = wb_svc.get_workbench_item(INSTRUMENT, "ta", track="who", item_key="Id10010")
            lbl = next(r for r in item["rows"] if r["field_key"] == "question:Id10010:label")
            self.assertTrue(
                any(
                    p["text"] == "(Id10010) நேர்காணல் செய்பவரின் பெயர்"
                    and any(b["label"] == "GPT" for b in p["badges"])
                    for p in lbl["proposals"]
                )
            )
            # And rebuilding without --force skips already-cached fields!
            _, _, stats_after = batch_svc.build_openai_batch_requests(
                INSTRUMENT, "ta", scope="instrument", force=False
            )
            self.assertGreater(stats_after["skipped_cached"], 50)
            self.assertEqual(
                db.session.query(MapTranslationProposal).filter_by(
                    scope_type=SCOPE_INSTRUMENT, item_key="Id10010", field_key="question:Id10010:constraint_message"
                ).count(),
                0,
            )

            # 3. CLI runner smoke check for submit --dry-run (OpenAI & Anthropic)
            runner = self.app.test_cli_runner()
            cli_dry = runner.invoke(
                args=[
                    "instrument-translations",
                    "batch-proposals-submit",
                    INSTRUMENT,
                    "ta",
                    "--dry-run",
                    "--model",
                    "gpt-6.2-sol-healthcare",
                ]
            )
            self.assertEqual(cli_dry.exit_code, 0, cli_dry.output)
            self.assertIn("gpt-6.2-sol-healthcare", cli_dry.output)
            self.assertIn("est_batch_cost=$", cli_dry.output)

            cli_ant = runner.invoke(
                args=[
                    "instrument-translations",
                    "batch-proposals-submit",
                    INSTRUMENT,
                    "ta",
                    "--provider",
                    "anthropic",
                    "--dry-run",
                ]
            )
            self.assertEqual(cli_ant.exit_code, 0, cli_ant.output)
            self.assertIn("[anthropic:instrument] claude-sonnet-5-5", cli_ant.output)

    def test_anthropic_message_batches_submit_and_import(self):
        old_a = self.app.config.get("ANTHROPIC_API_KEY", "")
        self.addCleanup(self.app.config.__setitem__, "ANTHROPIC_API_KEY", old_a)
        self.app.config["ANTHROPIC_API_KEY"] = "test-anthropic-key"

        with tempfile.TemporaryDirectory() as outdir:
            _, manifest_ant, _ = batch_svc.build_batch_requests(
                INSTRUMENT, "ta", provider="anthropic", scope="instrument"
            )
            cid_10010 = next(
                cid for cid, m in manifest_ant["requests"].items()
                if any(f["item_key"] == "Id10010" for f in m["fields"])
            )
            fields_10010 = manifest_ant["requests"][cid_10010]["fields"]
            reply_10010 = [
                "(Id10010) VA நேர்காணலர் பெயர்" if i == 0 else "अवैध हिंदी"
                for i in range(len(fields_10010))
            ]

            fake_client = mock.MagicMock()
            fake_client.messages.batches.create.return_value = SimpleNamespace(
                id="msgbatch_ant_123", processing_status="in_progress"
            )
            with mock.patch("app.services.translation_batch_proposals._anthropic_client", return_value=fake_client):
                sub = batch_svc.submit_batch(
                    INSTRUMENT, "ta", provider="anthropic", scope="instrument", out_dir=outdir
                )
            self.assertTrue(sub["submitted"])
            self.assertEqual(sub["provider"], "anthropic")
            self.assertEqual(sub["batch_id"], "msgbatch_ant_123")

            # In-progress retrieve -> imported=False
            fake_client.messages.batches.retrieve.return_value = SimpleNamespace(
                id="msgbatch_ant_123",
                processing_status="in_progress",
                request_counts={"processing": 1},
            )
            with mock.patch("app.services.translation_batch_proposals._anthropic_client", return_value=fake_client):
                pending = batch_svc.import_batch("msgbatch_ant_123", out_dir=outdir)
            self.assertFalse(pending["imported"])

            # Ended -> import succeeded response & reject invalid script
            fake_client.messages.batches.retrieve.return_value = SimpleNamespace(
                id="msgbatch_ant_123",
                processing_status="ended",
                request_counts={"succeeded": 1},
            )
            fake_item = SimpleNamespace(
                custom_id=cid_10010,
                result=SimpleNamespace(
                    type="succeeded",
                    message=SimpleNamespace(
                        usage=SimpleNamespace(
                            input_tokens=2200,
                            cache_read_input_tokens=0,
                            output_tokens=1800,
                        ),
                        content=[SimpleNamespace(type="text", text=json.dumps(reply_10010, ensure_ascii=False))],
                    ),
                ),
            )
            fake_client.messages.batches.results.return_value = [fake_item]
            with mock.patch("app.services.translation_batch_proposals._anthropic_client", return_value=fake_client):
                imp = batch_svc.import_batch(
                    "msgbatch_ant_123", out_dir=outdir, actor_id=self.base_admin_user.user_id
                )

            self.assertTrue(imp["imported"])
            self.assertEqual(imp["provider"], "anthropic")
            self.assertEqual(imp["proposals_saved"], 1)
            self.assertGreaterEqual(imp["proposals_rejected"], 1)
            self.assertGreater(imp["actual_cost_usd"], 0)

            item = wb_svc.get_workbench_item(INSTRUMENT, "ta", track="who", item_key="Id10010")
            lbl = next(r for r in item["rows"] if r["field_key"] == "question:Id10010:label")
            self.assertTrue(
                any(
                    p["text"] == "(Id10010) VA நேர்காணலர் பெயர்"
                    and any(b["label"] == "Sonnet" for b in p["badges"])
                    for p in lbl["proposals"]
                )
            )

    def test_cli_proposal_pack_export_and_partial_import_with_fanout(self):
        with tempfile.TemporaryDirectory() as outdir:
            exp = batch_svc.export_cli_proposal_pack(
                INSTRUMENT,
                "ta",
                cli="codex",
                scope="all",
                model="gpt-6.2-sol",
                chunk_items=20,
                chunk_chars=3000,
                out_dir=outdir,
            )
            pack_path = Path(exp["pack_path"])
            self.assertTrue(pack_path.is_file())
            self.assertGreater(exp["chunk_count"], 5)
            # Static system prompt holds rules + full glossary (well above 1,024-token prefix cache threshold)
            self.assertGreater(exp["static_system_prompt_chars"], 3500)

            pack = json.loads(pack_path.read_text(encoding="utf-8"))
            self.assertEqual(pack["cli"], "codex")
            self.assertIn("choice:YES_NO_DK_REF/yes:label", pack["fanout"])

            c_10010 = next(
                c for c in pack["chunks"] if any(f["item_key"] == "Id10010" for f in c["fields"])
            )
            c_yes = next(
                c
                for c in pack["chunks"]
                if any(f["field_key"] == "choice:YES_NO_DK_REF/yes:label" for f in c["fields"])
            )
            # Guarantee two distinct records written if c_10010 == c_yes
            if c_10010["chunk_id"] == c_yes["chunk_id"]:
                selected_chunks = [c_10010]
            else:
                selected_chunks = [c_10010, c_yes]

            def _mock_translations(chunk):
                out = []
                for f in chunk["fields"]:
                    if f["field_key"] == "question:Id10010:label":
                        out.append("(Id10010) நேர்காணல் செய்பவரின் பெயர்")
                    elif f["field_key"] == "question:Id10010:constraint_message":
                        out.append("अवैध देवनागरी")  # invalid script -> rejected
                    elif f["field_key"] == "choice:YES_NO_DK_REF/yes:label":
                        out.append("ஆம்")
                    else:
                        # Valid Tamil placeholder-preserving text for other fields in same chunk
                        out.append(f"({f['item_key']}) தமிழ் சோதனை உரை" if f["item_key"].startswith("Id") else "தமிழ் சோதனை உரை")
                return out

            results_path = pack_path.with_name(pack_path.name.replace("_pack.json", ".results.jsonl"))
            lines = [
                json.dumps({
                    "chunk_id": c["chunk_id"],
                    "chunk_hash": c["chunk_hash"],
                    "cli": "codex",
                    "provider": "openai",
                    "model": "gpt-6.2-sol",
                    "locale_code": "ta",
                    "translations": _mock_translations(c),
                    "usage": {"input_tokens": 2000, "cached_tokens": 1500, "cache_write_tokens": 0, "output_tokens": 180},
                }, ensure_ascii=False)
                for c in selected_chunks
            ]
            # Also verify hash mismatch chunk fails cleanly
            other_chunk = next(c for c in pack["chunks"] if c not in selected_chunks)
            lines.append(json.dumps({
                "chunk_id": other_chunk["chunk_id"],
                "chunk_hash": "stale-hash",
                "translations": ["தமிழ்"] * len(other_chunk["fields"]),
            }))
            results_path.write_text("\n".join(lines) + "\n", encoding="utf-8")

            imp = batch_svc.import_cli_proposal_pack(
                pack_path, actor_id=self.base_admin_user.user_id
            )
            self.assertEqual(imp["chunks_ok"], len(selected_chunks))
            self.assertEqual(imp["chunks_failed"], 1)
            self.assertEqual(imp["chunks_missing"], len(pack["chunks"]) - len(selected_chunks) - 1)
            self.assertGreaterEqual(imp["proposals_saved"], 50)
            self.assertGreaterEqual(imp["proposals_rejected"], 1)
            self.assertEqual(imp["cached_tokens"], 1500 * len(selected_chunks))

            # Re-exporting without --force skips newly imported items
            exp_after = batch_svc.export_cli_proposal_pack(
                INSTRUMENT, "ta", cli="codex", scope="all", model="gpt-6.2-sol", out_dir=outdir
            )
            self.assertGreater(exp_after["skipped_cached"], 50)

            # Flask CLI smoke check
            runner = self.app.test_cli_runner()
            cli_exp = runner.invoke(
                args=["instrument-translations", "cli-proposals-export", INSTRUMENT, "ta", "--cli", "codex", "--out-dir", outdir]
            )
            self.assertEqual(cli_exp.exit_code, 0, cli_exp.output)
            self.assertIn("chunks=", cli_exp.output)

    def test_host_cli_runner_parsers_and_local_checkpoint_resume(self):
        import importlib.util

        script_path = Path(__file__).resolve().parents[2] / "scripts" / "run-cli-proposals.py"
        spec = importlib.util.spec_from_file_location("run_cli_proposals", script_path)
        runner_mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(runner_mod)

        codex_stdout = "\n".join([
            json.dumps({"type": "thread.started", "thread_id": "t1"}),
            json.dumps({"type": "item.completed", "item": {"type": "agent_message", "text": "{}"}}),
            json.dumps({
                "type": "turn.completed",
                "usage": {"input_tokens": 2200, "cached_input_tokens": 1700, "output_tokens": 140},
            }),
        ])
        t_codex, u_codex, tid_codex = runner_mod.parse_codex_output(
            codex_stdout, json.dumps({"translations": ["வணக்கம்", "நன்றி"]})
        )
        self.assertEqual(t_codex, ["வணக்கம்", "நன்றி"])
        self.assertEqual(tid_codex, "t1")
        self.assertEqual(u_codex["input_tokens"], 2200)
        self.assertEqual(u_codex["cached_tokens"], 1700)

        delta = runner_mod.compute_usage_delta(
            {"input_tokens": 41000, "cached_tokens": 19584, "output_tokens": 900, "reasoning_tokens": 0},
            {"input_tokens": 19800, "cached_tokens": 0, "output_tokens": 440, "reasoning_tokens": 0},
        )
        self.assertEqual(delta["input_tokens"], 21200)
        self.assertEqual(delta["cached_tokens"], 19584)
        self.assertEqual(delta["output_tokens"], 460)

        t_claude, u_claude = runner_mod.parse_claude_output(json.dumps({
            "is_error": False,
            "structured_output": {"translations": ["வணக்கம்"]},
            "usage": {"input_tokens": 100, "cache_read_input_tokens": 1800, "cache_creation_input_tokens": 0, "output_tokens": 45},
        }))
        self.assertEqual(t_claude, ["வணக்கம்"])
        self.assertEqual(u_claude["input_tokens"], 1900)
        self.assertEqual(u_claude["cached_tokens"], 1800)

        t_agy, u_agy = runner_mod.parse_agy_output(json.dumps({
            "status": "SUCCESS",
            "structured_output": {"translations": ["வணக்கம்"]},
            "usage": {"input_tokens": 12000, "cache_read_tokens": 10000, "output_tokens": 30, "thinking_tokens": 0},
        }))
        self.assertEqual(t_agy, ["வணக்கம்"])
        self.assertEqual(u_agy["cached_tokens"], 10000)

        with tempfile.TemporaryDirectory() as tmp:
            tpath = Path(tmp)
            pack_file = tpath / "WHO_2022_VA_ta_codex_gpt_pack.json"
            pack_file.write_text(json.dumps({
                "format_version": 1,
                "cli": "codex",
                "provider": "openai",
                "model": "gpt-6.2-sol",
                "instrument_code": "WHO_2022_VA",
                "locale_code": "ta",
                "static_system_prompt": "static rules",
                "chunks": [
                    {"chunk_id": "c1", "chunk_hash": "h1", "items": [{"text": "Yes", "context": ""}], "fields": []},
                    {"chunk_id": "c2", "chunk_hash": "h2", "items": [{"text": "No", "context": ""}], "fields": []},
                ],
            }), encoding="utf-8")
            results_file = tpath / "WHO_2022_VA_ta_codex_gpt.results.jsonl"
            results_file.write_text(json.dumps({
                "chunk_id": "c1",
                "chunk_hash": "h1",
                "cli": "codex",
                "model": "gpt-6.2-sol",
                "translations": ["ஆம்"],
                "usage": {"input_tokens": 1500, "cached_tokens": 0, "cache_write_tokens": 0, "output_tokens": 20},
            }) + "\n", encoding="utf-8")

            calls = []
            def fake_invoke(**kwargs):
                calls.append(kwargs["chunk"]["chunk_id"])
                return ["இல்லை"], {"input_tokens": 1500, "cached_tokens": 1200, "cache_write_tokens": 0, "output_tokens": 22, "reasoning_tokens": 0}

            with mock.patch.object(runner_mod, "invoke_cli_chunk", side_effect=fake_invoke):
                rc = runner_mod.main([str(pack_file), "--scratch-cwd", str(tpath / "cwd"), "--pause-seconds", "0"])
            self.assertEqual(rc, 0)
            # Only c2 ran because c1 was already checkpointed locally!
            self.assertEqual(calls, ["c2"])
            saved_lines = results_file.read_text(encoding="utf-8").splitlines()
            self.assertEqual(len(saved_lines), 2)
