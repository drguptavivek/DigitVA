"""Vertex AI as the second machine provider, with context (no network)."""
import json
from unittest import mock

from app import db
from app.models.mas_instrument_locales import MapInstrumentTranslations
from app.models.mas_ui_string_override import MasUiStringOverride
from app.services import anthropic_translation_service as anthropic_svc
from app.services import instrument_translation_machine_job as inst_job
from app.services import machine_translation_context as ctx
from app.services import machine_translation_service as azure
from app.services import ui_string_machine_job as ui_job
from app.services import vertex_translation_service as vertex
from tests.base import BaseTestCase
from tests.services.test_instrument_translation_machine import INSTRUMENT, Q
from tests.services.test_instrument_translation_machine import Base as InstrumentBase
from tests.services.test_ui_string_machine import Base as UiBase


def echo_reply(prompt: str, settings=None) -> str:
    """A fake model: translate every item as "[hi] <text>"."""
    items = json.loads(prompt.split("Items:\n", 1)[1])
    return json.dumps([f"[hi] {i['text']}" for i in items], ensure_ascii=False)


def echo_reply_for(text: str) -> str:
    return json.dumps([f"[hi] {text}"], ensure_ascii=False)


class _Err(Exception):
    def __init__(self, code):
        self.code = code


class VertexClientTests(BaseTestCase):
    def setUp(self):
        super().setUp()
        self.app.config["VERTEX_PROJECT"] = "p"
        vertex._last_request[0] = None
        patcher = mock.patch.object(vertex, "_sleep")
        self.sleep = patcher.start()
        self.addCleanup(patcher.stop)

    def test_happy_path_and_contexts_reach_the_prompt(self):
        prompts = []
        with mock.patch.object(vertex, "_generate", side_effect=lambda p, s=None: prompts.append(p) or echo_reply(p)):
            out = vertex.translate_batch(["Head", "Name"], "hi", ["Relationship to head of household", "x"])
        self.assertEqual(out, ["[hi] Head", "[hi] Name"])
        self.assertIn("Relationship to head of household", prompts[0])
        self.assertIn("to Hindi", prompts[0])

    def test_placeholders_and_markup_survive(self):
        text = 'Hello ${name} {n} <span style="x">b</span> & more'
        with mock.patch.object(vertex, "_generate", side_effect=echo_reply):
            self.assertEqual(vertex.translate_batch([text], "hi"), [f"[hi] {text}"])

    def test_wrong_length_or_shape_is_an_error(self):
        for reply in ('["x", "y", "z"]', "not json", '[1, 2]', '{"a": 1}'):
            with mock.patch.object(vertex, "_generate", return_value=reply):
                with self.assertRaises(azure.MachineTranslationError):
                    vertex.translate_batch(["a", "b"], "hi")

    def test_context_list_must_match(self):
        with self.assertRaises(azure.MachineTranslationError):
            vertex.translate_batch(["a", "b"], "hi", ["only one"])

    def test_retry_on_429_then_success_and_hard_refusal(self):
        calls = []

        def gen(prompt, settings=None):
            calls.append(1)
            if len(calls) == 1:
                raise _Err(429)
            return echo_reply(prompt)

        with mock.patch.object(vertex, "_generate", side_effect=gen):
            self.assertEqual(vertex.translate_batch(["a"], "hi"), ["[hi] a"])
        self.assertEqual(len(calls), 2)
        self.sleep.assert_called()
        with mock.patch.object(vertex, "_generate", side_effect=_Err(403)):
            with self.assertRaisesRegex(azure.MachineTranslationError, "refused"):
                vertex.translate_batch(["a"], "hi")

    def test_gives_up_after_the_retries(self):
        with mock.patch.object(vertex, "_generate", side_effect=_Err(503)) as gen:
            with self.assertRaisesRegex(azure.MachineTranslationError, "did not answer"):
                vertex.translate_batch(["a"], "hi")
        self.assertEqual(gen.call_count, vertex.MAX_ATTEMPTS)

    def test_not_configured(self):
        self.app.config["VERTEX_PROJECT"] = ""
        self.assertFalse(vertex.is_configured())
        with self.assertRaisesRegex(azure.NotConfigured, "Google Vertex AI is not configured"):
            vertex.translate_batch(["a"], "hi")

    def test_chunks_keep_contexts_aligned(self):
        seen = []
        with mock.patch.object(azure, "MAX_ITEMS", 2), \
                mock.patch.object(vertex, "_generate", side_effect=lambda p, s=None: seen.append(p) or echo_reply(p)):
            out = vertex.translate_batch(["a", "b", "c"], "hi", ["ca", "cb", "cc"])
        self.assertEqual(out, ["[hi] a", "[hi] b", "[hi] c"])
        self.assertEqual(len(seen), 2)
        items = seen[1].split("Items:\n", 1)[1]  # the rules text above may contain any letters
        self.assertIn("cc", items)
        self.assertNotIn("ca", items)


    def test_missing_credentials_fail_fast_and_a_network_error_is_retried(self):
        with mock.patch.object(vertex, "_generate", side_effect=RuntimeError("no ADC")) as gen:
            with self.assertRaises(azure.MachineTranslationError) as caught:
                list(vertex.translate_chunks(["Hello"], "hi"))
        self.assertEqual(gen.call_count, 1)  # not retried six times
        self.assertIn("project, location and credentials", str(caught.exception))
        with mock.patch.object(vertex, "_generate", side_effect=[TimeoutError(), echo_reply_for("Hello")]) as gen:
            self.assertEqual(vertex.translate_batch(["Hello"], "hi"), ["[hi] Hello"])
        self.assertEqual(gen.call_count, 2)

    def test_a_google_auth_transport_error_is_retried(self):
        class TransportError(Exception):
            pass

        with mock.patch.object(vertex, "_generate", side_effect=[TransportError("net"), echo_reply_for("Hello")]) as gen:
            self.assertEqual(vertex.translate_batch(["Hello"], "hi"), ["[hi] Hello"])
        self.assertEqual(gen.call_count, 2)

    def test_requests_are_split_into_small_chunks(self):
        sizes = []

        def gen(prompt, settings=None):
            sizes.append(len(json.loads(prompt.split("Items:\n", 1)[1])))
            return echo_reply(prompt)

        with mock.patch.object(vertex, "_generate", side_effect=gen):
            out = vertex.translate_batch([f"T{i}" for i in range(60)], "hi")
        self.assertEqual(sizes, [25, 25, 10])
        self.assertEqual(out[59], "[hi] T59")


    def test_a_malformed_reply_is_retried_as_halves(self):
        calls = []

        def gen(prompt, settings=None):
            items = json.loads(prompt.split("Items:\n", 1)[1])
            calls.append(len(items))
            return "not json" if len(items) == 4 else echo_reply(prompt)

        with mock.patch.object(vertex, "_generate", side_effect=gen):
            out = vertex.translate_batch(["a", "b", "c", "d"], "hi")
        self.assertEqual(out, ["[hi] a", "[hi] b", "[hi] c", "[hi] d"])
        self.assertEqual(calls, [4, 2, 2])

    def test_a_single_text_with_a_malformed_reply_fails(self):
        with mock.patch.object(vertex, "_generate", return_value="not json"):
            with self.assertRaises(azure.MachineTranslationError):
                vertex.translate_batch(["a"], "hi")

    def test_a_reply_that_wraps_each_translation_in_an_object_is_unwrapped(self):
        reply = json.dumps([{"text": "[hi] a"}, {"translation": "[hi] b"}])
        with mock.patch.object(vertex, "_generate", return_value=reply):
            self.assertEqual(vertex.translate_batch(["a", "b"], "hi"), ["[hi] a", "[hi] b"])

    def test_the_prompt_quotes_only_the_glossary_terms_the_request_uses(self):
        vertex._glossary.cache_clear()
        self.addCleanup(vertex._glossary.cache_clear)
        glossary = {"ta": {"respondent": "பதிலளிப்பவர்", "consent": "ஒப்புதல்"}}
        seen = []
        with mock.patch.object(vertex, "_glossary", return_value=glossary), \
                mock.patch.object(vertex, "_generate", side_effect=lambda p, s=None: seen.append(p) or echo_reply(p)):
            vertex.translate_batch(["Ask the respondent."], "ta", ["where the question sits"])
        self.assertIn("respondent = பதிலளிப்பவர்", seen[0])
        self.assertNotIn("consent =", seen[0])
        with mock.patch.object(vertex, "_glossary", return_value=glossary), \
                mock.patch.object(vertex, "_generate", side_effect=lambda p, s=None: seen.append(p) or echo_reply(p)):
            vertex.translate_batch(["Nothing relevant."], "ta")
        self.assertNotIn("Glossary", seen[1])

    def test_the_shipped_glossary_loads_and_has_only_questionnaire_terms(self):
        vertex._glossary.cache_clear()
        self.addCleanup(vertex._glossary.cache_clear)
        glossary = vertex._glossary()
        self.assertIn("respondent", glossary["ta"])
        self.assertNotIn("sync", glossary["ta"])  # an app-screen word
        new_13 = ("bho", "es", "fr", "id", "lo", "mai", "ms", "my", "ne", "pt", "si", "th", "vi")
        for code in ("or", "mr", "bn", "ml", "te", "pa", "as", "kok", *new_13, "af", "ceb", "fil", "sw", "zu"):
            self.assertGreaterEqual(len(glossary[code]), 50, code)
            for forbidden in ("sync", "draft", "case"):
                self.assertNotIn(forbidden, glossary[code], (code, forbidden))
            for term in glossary[code].values():
                self.assertTrue(azure.script_ok(code, term), (code, term))

    def test_glossary_block_prioritizes_longer_terms_and_caps_at_50(self):
        vertex._glossary.cache_clear()
        self.addCleanup(vertex._glossary.cache_clear)
        terms = {f"t{i:02d}": f"w{i}" for i in range(60)}
        terms["death certificate"] = "मृत्यू प्रमाणपत्र"
        terms["death"] = "मृत्यू"
        haystack_text = " ".join(terms)
        with mock.patch.object(vertex, "_glossary", return_value={"mr": terms}):
            block = vertex._glossary_block("mr", [haystack_text], [])
        self.assertIn("Bounded glossary", block)
        self.assertIn("- death certificate = मृत्यू प्रमाणपत्र", block)
        self.assertLess(block.index("- death certificate ="), block.index("- death ="))
        self.assertEqual(block.count("\n- "), 50)


class ProviderSelectionTests(BaseTestCase):
    def test_default_vertex_and_unknown(self):
        self.assertIs(azure.provider(), azure.sys.modules[azure.__name__])
        self.app.config["MACHINE_TRANSLATION_PROVIDER"] = "vertex"
        self.assertIs(azure.provider(), vertex)
        self.app.config["MACHINE_TRANSLATION_PROVIDER"] = "Azure"
        self.assertEqual(azure.provider().NAME, "Azure Translator")
        self.app.config["MACHINE_TRANSLATION_PROVIDER"] = "typo"
        self.assertEqual(azure.provider().NAME, "Azure Translator")
        self.app.config["MACHINE_TRANSLATION_PROVIDER"] = "azure"


class ContextBuilderTests(BaseTestCase):
    REF = {
        (Q, "rel", "label"): "Relationship to head of household",
        (Q, "rel", "hint"): "Ask who they are",
        (Q, "rel", "constraint_message"): "Pick one",
        ("choice", "rel_list/h", "label"): "Head",
        ("choice", "rel_list/s", "label"): "Spouse",
        ("choice", "rel_list/c", "label"): "Child",
        (Q, "layer_q", "label"): "A layer question",
    }
    QUESTIONS = [
        {"name": "rel", "listName": "rel_list", "sectionPath": ["Household", "Respondent"]},
        {"name": "other", "listName": "rel_list", "sectionPath": ["Household"]},
    ]

    def test_choice_gets_its_question_and_siblings(self):
        note = ctx.instrument_contexts(self.REF, self.QUESTIONS)(("choice", "rel_list/h", "label"))
        self.assertIn("Relationship to head of household", note)
        self.assertIn("Spouse; Child", note)
        self.assertNotIn("Head;", note)

    def test_hint_and_constraint_get_group_and_question(self):
        build = ctx.instrument_contexts(self.REF, self.QUESTIONS)
        for field in ("hint", "constraint_message"):
            note = build((Q, "rel", field))
            self.assertIn("Household > Respondent", note)
            self.assertIn("Relationship to head of household", note)
        label_note = build((Q, "rel", "label"))
        self.assertIn("Household > Respondent", label_note)
        self.assertNotIn("belongs to the question", label_note)

    def test_unknown_layer_question_still_has_a_note(self):
        self.assertTrue(ctx.instrument_contexts(self.REF, self.QUESTIONS)((Q, "layer_q", "label")))

    def test_notes_are_capped(self):
        ref = {("choice", f"big/{i}", "label"): "x" * 500 for i in range(50)}
        ref[(Q, "q", "label")] = "y" * 500
        ref[(Q, "q", "hint")] = "z" * 500
        translated = {(Q, "q", "label"): "t" * 500}
        build = ctx.instrument_contexts(ref, [{"name": "q", "listName": "big"}], translated=translated)
        choice_note = build(("choice", "big/0", "label"))
        self.assertLess(len(choice_note), 2500)
        self.assertEqual(choice_note.count("; ") + 1, ctx._MAX_SIBLINGS)
        q_note = build((Q, "q", "label"))
        self.assertLess(len(q_note), 2500)

    def test_context_includes_human_question_wording_and_answer_options(self):
        ref = dict(self.REF)
        ref[(Q, "rel", "guidance_hint")] = "Guidance"
        translated = {(Q, "rel", "label"): "कुटुंबप्रमुखाशी नाते काय?"}
        build = ctx.instrument_contexts(ref, self.QUESTIONS, translated=translated)
        for field in ("hint", "guidance_hint", "constraint_message"):
            note = build((Q, "rel", field))
            self.assertIn('Existing target-language wording of that question: "कुटुंबप्रमुखाशी नाते काय?".', note)
            self.assertIn("Answer options: Head; Spouse; Child.", note)
        choice_note = build(("choice", "rel_list/h", "label"))
        self.assertIn('Existing target-language wording of that question: "कुटुंबप्रमुखाशी नाते काय?".', choice_note)
        label_note = build((Q, "rel", "label"))
        self.assertIn('Question hint: "Ask who they are".', label_note)
        self.assertIn("Answer options: Head; Spouse; Child.", label_note)
        self.assertNotIn("Existing target-language wording", label_note)

    def test_ui_note_has_key_and_same_prefix_neighbours(self):
        english = {"loginTitle": "Sign in", "loginHelp": "Use it", "navCoding": "Coding"}
        note = ctx.ui_contexts(english)("loginTitle")
        self.assertIn("loginTitle", note)
        self.assertIn('loginHelp = "Use it"', note)
        self.assertNotIn("navCoding", note)


class InstrumentJobVertexTests(InstrumentBase):
    def test_vertex_drafts_flow_into_machine_rows_with_context(self):
        self.app.config.update(MACHINE_TRANSLATION_PROVIDER="vertex", VERTEX_PROJECT="p")
        self.addCleanup(self.app.config.update, MACHINE_TRANSLATION_PROVIDER="azure")
        with mock.patch.object(vertex, "translate_chunks",
                               side_effect=lambda t, lang, c=None: iter([[f"[{lang}] {x}" for x in t]])) as m:
            status = inst_job.run(locales=["hi"])
        texts, target, contexts = m.call_args.args
        self.assertEqual(target, "hi")
        self.assertEqual(len(contexts), len(texts))
        self.assertTrue(all(contexts))
        self.assertEqual(status["provider"], "Google Vertex AI")
        row = db.session.get(MapInstrumentTranslations, (INSTRUMENT, "hi", Q, "a_new", "label"))
        self.assertEqual((row.text, row.source), ("[hi] What is the name?", "machine"))

    def test_human_question_labels_reach_context_but_machine_labels_do_not(self):
        from datetime import UTC, datetime
        ref = {
            (Q, "b_held", "label"): "Held label",
            (Q, "b_held", "hint"): "Held hint",
            (Q, "m_draft", "label"): "Machine label",
            (Q, "m_draft", "hint"): "Machine hint",
        }
        db.session.add(MapInstrumentTranslations(
            instrument_code=INSTRUMENT, locale_code="hi", item_kind=Q, item_key="m_draft",
            field="label", text="मशीन लेबल", source="machine", updated_at=datetime.now(UTC),
        ))
        db.session.commit()
        self.app.config.update(MACHINE_TRANSLATION_PROVIDER="vertex", VERTEX_PROJECT="p")
        self.addCleanup(self.app.config.update, MACHINE_TRANSLATION_PROVIDER="azure")
        with mock.patch.object(inst_job, "reference_items", return_value=ref), \
                mock.patch.object(vertex, "translate_chunks",
                                  side_effect=lambda t, lang, c=None: iter([[f"[{lang}] {x}" for x in t]])) as m:
            inst_job.run(locales=["hi"])
        texts, _, contexts = m.call_args.args
        by_text = dict(zip(texts, contexts))
        self.assertIn('Existing target-language wording of that question: "मौजूद".', by_text["Held hint"])
        self.assertNotIn("मशीन लेबल", by_text["Machine hint"])
        self.assertNotIn("Existing target-language wording", by_text["Machine hint"])

    def test_vertex_not_configured_names_the_provider(self):
        self.app.config.update(MACHINE_TRANSLATION_PROVIDER="vertex", VERTEX_PROJECT="")
        self.addCleanup(self.app.config.update, MACHINE_TRANSLATION_PROVIDER="azure")
        with self.assertRaisesRegex(azure.NotConfigured, "Google Vertex AI is not configured"):
            inst_job.run(locales=["hi"])

    def test_kok_targets_kok_on_vertex_with_glossary_and_gom_on_azure(self):
        from datetime import UTC, datetime

        from app.models.mas_instrument_locales import MasInstrumentLocales

        self.assertEqual(inst_job.azure_code("kok"), "gom")
        if db.session.get(MasInstrumentLocales, (INSTRUMENT, "kok")) is None:
            db.session.add(MasInstrumentLocales(
                instrument_code=INSTRUMENT, locale_code="kok", language_name="Konkani",
                version=1, updated_at=datetime.now(UTC),
            ))
            db.session.commit()
        ref = {(Q, "q_resp", "label"): "Ask the respondent."}
        prompts = []
        vertex._glossary.cache_clear()
        self.addCleanup(vertex._glossary.cache_clear)
        self.app.config.update(MACHINE_TRANSLATION_PROVIDER="vertex", VERTEX_PROJECT="p")
        self.addCleanup(self.app.config.update, MACHINE_TRANSLATION_PROVIDER="azure")
        with mock.patch.object(inst_job, "reference_items", return_value=ref), \
                mock.patch.object(vertex, "_glossary", return_value={"kok": {"respondent": "जवाब दिवपी"}}), \
                mock.patch.object(vertex, "translate_chunks", wraps=vertex.translate_chunks) as wrap_tc, \
                mock.patch.object(vertex, "_generate", side_effect=lambda p, s=None: prompts.append(p) or json.dumps(["जवाब दिवपीकडेन विचारात."])):
            inst_job.run(locales=["kok"])
        self.assertEqual(wrap_tc.call_args.args[1], "kok")
        self.assertIn("to Konkani (Devanagari script)", prompts[0])
        self.assertIn("respondent = जवाब दिवपी", prompts[0])

        self.app.config["MACHINE_TRANSLATION_PROVIDER"] = "azure"
        ref_az = {(Q, "q_resp2", "label"): "Ask again."}
        with mock.patch.object(inst_job, "reference_items", return_value=ref_az), \
                mock.patch.object(azure, "translate_chunks",
                                  side_effect=lambda t, lang: iter([["परतून विचारात."]])) as az_m:
            inst_job.run(locales=["kok"])
        self.assertEqual(az_m.call_args.args[1], "gom")


class UiJobVertexTests(UiBase):
    def test_vertex_drafts_flow_into_machine_rows_with_context(self):
        self.app.config.update(MACHINE_TRANSLATION_PROVIDER="vertex", VERTEX_PROJECT="p")
        self.addCleanup(self.app.config.update, MACHINE_TRANSLATION_PROVIDER="azure")
        with mock.patch.object(vertex, "translate_chunks",
                               side_effect=lambda t, lang, c=None: iter([[f"[{lang}] {x}" for x in t]])) as m:
            status = ui_job.run(locales=["hi"])
        texts, target, contexts = m.call_args.args
        self.assertEqual(texts, ["Use the existing sign-in."])
        self.assertIn("loginHelp", contexts[0])
        self.assertIn("loginTitle", contexts[0])  # neighbour with the same prefix
        self.assertEqual(status["provider"], "Google Vertex AI")
        row = db.session.get(MasUiStringOverride, ("hi", "loginHelp"))
        self.assertEqual((row.text, row.source), ("[hi] Use the existing sign-in.", "machine"))

    def test_azure_default_gets_no_contexts(self):
        with mock.patch.object(azure, "translate_chunks", side_effect=lambda t, lang: iter([list(t)])) as m:
            status = ui_job.run(locales=["hi"])
        self.assertEqual(len(m.call_args.args), 2)
        self.assertEqual(status["provider"], "Azure Translator")


class PerRunOverrideTests(InstrumentBase):
    """--model/--location/provider per run: validated, applied, always restored."""

    def setUp(self):
        super().setUp()
        self.app.config.update(MACHINE_TRANSLATION_PROVIDER="vertex", VERTEX_PROJECT="p",
                               VERTEX_LOCATION="asia-south1", VERTEX_TRANSLATION_MODEL="old-model")
        self.addCleanup(self.app.config.update, MACHINE_TRANSLATION_PROVIDER="azure")

    def test_validation(self):
        for bad in ({"model": "a b"}, {"model": "x" * 65}, {"model": "m;rm"}, {"location": "Asia"},
                    {"location": "a/b"}, {"provider": "gcp"}):
            with self.assertRaises(ValueError, msg=bad):
                azure.validate_overrides(**bad)
        azure.validate_overrides(model="gemini-4-argon", location="global")

    def test_error_never_echoes_value(self):
        with self.assertRaises(ValueError) as cm:
            azure.validate_overrides(model="sekret value")
        self.assertNotIn("sekret", str(cm.exception))

    def test_azure_with_model_refused(self):
        with self.assertRaisesRegex(ValueError, "only to the vertex"):
            azure.validate_overrides(provider="azure", model="m")
        self.app.config["MACHINE_TRANSLATION_PROVIDER"] = "azure"
        with self.assertRaisesRegex(ValueError, "only to the vertex"):
            azure.validate_overrides(location="global")

    def _config(self):
        return self.app.config.copy()

    def _capture_client(self, seen):
        """Patch the SDK seam: record project/location/model of the call, reply like the model."""
        class _Models:
            def generate_content(_self, model, contents, config):
                seen["model"] = model
                return mock.Mock(text=echo_reply(contents))

        def client(project, location):
            seen.update(project=project, location=location)
            return mock.Mock(models=_Models())
        return mock.patch.object(vertex, "_client", side_effect=client)

    def test_override_reaches_the_vertex_call_and_config_is_never_written(self):
        seen, during = {}, []
        before = self._config()
        real = vertex._generate

        def spy(prompt, settings=None):
            during.append(self._config())
            return real(prompt, settings)
        with self._capture_client(seen), mock.patch.object(vertex, "_generate", side_effect=spy):
            status = inst_job.run(locales=["hi"], overrides={"model": "gemini-4-argon", "location": "global"})
        self.assertEqual(seen, {"project": "p", "location": "global", "model": "gemini-4-argon"})
        self.assertEqual((status["model"], status["location"]), ("gemini-4-argon", "global"))
        self.assertTrue(during)
        self.assertTrue(all(c == before for c in during))
        self.assertEqual(self._config(), before)

    def test_without_override_the_config_values_are_used(self):
        seen = {}
        with self._capture_client(seen):
            inst_job.run(locales=["hi"])
        self.assertEqual(seen, {"project": "p", "location": "asia-south1", "model": "old-model"})

    def test_config_unchanged_when_run_raises_or_is_refused(self):
        before = self._config()
        with mock.patch.object(vertex, "translate_chunks", side_effect=RuntimeError("boom")):
            with self.assertRaises(RuntimeError):
                inst_job.run(locales=["hi"], overrides={"model": "m2", "location": "global"})
        with self.assertRaises(ValueError):
            inst_job.run(locales=["hi"], overrides={"model": "bad value"})
        self.assertEqual(self._config(), before)

    def test_provider_override_picks_the_module_without_touching_config(self):
        self.app.config["MACHINE_TRANSLATION_PROVIDER"] = "azure"
        self.assertIs(azure.provider("vertex"), vertex)
        self.assertEqual(azure.provider().NAME, "Azure Translator")
        self.assertEqual(self.app.config["MACHINE_TRANSLATION_PROVIDER"], "azure")

    def test_instrument_route_passes_and_rejects(self):
        url = "/admin/api/instrument-translations/machine-translate"
        self._login(self.base_admin_id)
        h = self._csrf_headers()
        target = "app.tasks.instrument_translation_tasks.machine_translate_instrument.delay"
        with mock.patch(target) as delay:
            r = self.client.post(url, json={"locales": ["hi"], "model": "gemini-4-argon", "location": "global"},
                                 headers=h)
        self.assertEqual(r.status_code, 202)
        delay.assert_called_once_with(
            ["hi"], overrides={"model": "gemini-4-argon", "location": "global"})
        with mock.patch(target) as delay:
            for body in ({"model": "bad value"}, {"location": "X"}, {"provider": "azure", "model": "m"}):
                self.assertEqual(self.client.post(url, json=body, headers=h).status_code, 400, body)
        delay.assert_not_called()
        self.assertEqual(self.app.config["VERTEX_TRANSLATION_MODEL"], "old-model")

    def test_translator_cannot_use_override_route(self):
        self._login(self.base_coder_id)
        url = "/admin/api/instrument-translations/machine-translate"
        r = self.client.post(url, json={"model": "m"}, headers=self._csrf_headers())
        self.assertEqual(r.status_code, 403)


class UiPerRunOverrideTests(UiBase):
    RUN = "/admin/api/ui-strings/machine-translate"

    def setUp(self):
        super().setUp()
        self.app.config.update(MACHINE_TRANSLATION_PROVIDER="vertex", VERTEX_PROJECT="p",
                               VERTEX_LOCATION="asia-south1", VERTEX_TRANSLATION_MODEL="old-model")
        self.addCleanup(self.app.config.update, MACHINE_TRANSLATION_PROVIDER="azure")

    def test_run_records_and_leaves_config_alone(self):
        before = self.app.config.copy()
        with mock.patch.object(vertex, "translate_chunks",
                               side_effect=lambda t, lang, c=None, settings=None: iter(
                                   [[f"[{lang}] {x}" for x in t]])) as m:
            status = ui_job.run(locales=["hi"], overrides={"model": "gemini-4-argon", "location": "global"})
        self.assertEqual(m.call_args.kwargs["settings"], {"model": "gemini-4-argon", "location": "global"})
        self.assertEqual((status["model"], status["location"]), ("gemini-4-argon", "global"))
        self.assertEqual(self.app.config, before)

    def test_run_azure_with_model_refused(self):
        with self.assertRaises(ValueError):
            ui_job.run(locales=["hi"], overrides={"provider": "azure", "model": "m"})

    def test_route_passes_and_rejects(self):
        self._login(self.base_admin_id)
        h = self._csrf_headers()
        target = "app.tasks.ui_string_tasks.machine_translate_ui_strings.delay"
        with mock.patch(target) as delay:
            r = self.client.post(self.RUN, json={"locales": ["hi"], "model": "m-1", "location": "global"}, headers=h)
            self.assertEqual(r.status_code, 202)
            delay.assert_called_once_with(["hi"], overrides={"model": "m-1", "location": "global"})
            delay.reset_mock()
            for body in ({"model": "bad value"}, {"location": "X"}, {"provider": "azure", "model": "m"}):
                self.assertEqual(self.client.post(self.RUN, json=body, headers=h).status_code, 400, body)
            delay.assert_not_called()

    def test_cli_validation(self):
        from app.commands.ui_strings import ui_strings_group
        runner = self.app.test_cli_runner()
        r = runner.invoke(ui_strings_group, ["machine-translate", "--dry-run", "--model", "bad value"])
        self.assertNotEqual(r.exit_code, 0)
        self.assertIn("model", r.output)
        r = runner.invoke(ui_strings_group, ["machine-translate", "--dry-run", "--provider", "azure",
                                             "--location", "global"])
        self.assertNotEqual(r.exit_code, 0)
        self.assertIn("vertex", r.output)
        r = runner.invoke(ui_strings_group, ["machine-translate", "--dry-run", "--locale", "hi",
                                             "--model", "gemini-4-argon", "--location", "global"])
        self.assertEqual(r.exit_code, 0, r.output)
        self.assertEqual(self.app.config["VERTEX_TRANSLATION_MODEL"], "old-model")

    def test_instrument_cli_validation(self):
        from app.commands.instrument_translations import instrument_translations_group
        r = self.app.test_cli_runner().invoke(
            instrument_translations_group, ["machine-translate", "--dry-run", "--location", "Bad Loc"])
        self.assertNotEqual(r.exit_code, 0)
        self.assertIn("location", r.output)


class _FakeRedis:
    def __init__(self):
        self.data = {}

    def set(self, key, value, nx=False, ex=None):
        if nx and key in self.data:
            return False
        self.data[key] = value
        return True

    def exists(self, key):
        return key in self.data

    def get(self, key):
        return self.data.get(key)

    def delete(self, key):
        self.data.pop(key, None)

    def expire(self, key, seconds):
        return True

    def scan_iter(self, match=None, count=None):
        prefix = (match or "").rstrip("*")
        return iter([k for k in self.data if k.startswith(prefix)])


class PerLanguageLockTests(BaseTestCase):
    def test_different_languages_run_together_and_the_same_language_does_not(self):
        client = _FakeRedis()
        key = inst_job._lock_key
        self.assertTrue(inst_job._acquire_all(client, "t1", [key("ta")]))
        self.assertTrue(inst_job._acquire_all(client, "t2", [key("kn"), key("gu")]))  # another language
        self.assertFalse(inst_job._acquire_all(client, "t3", [key("ta")]))  # the same language
        # All or none: "or" is free but "kn" is taken, so "or" must not stay locked.
        self.assertFalse(inst_job._acquire_all(client, "t4", [key("or"), key("kn")]))
        self.assertNotIn(key("or"), client.data)

    def test_is_running_sees_any_language_and_the_old_single_lock(self):
        client = _FakeRedis()
        with mock.patch.object(inst_job, "_redis", return_value=client):
            self.assertFalse(inst_job.is_running())
            client.data[inst_job._lock_key("ta")] = "t"
            self.assertTrue(inst_job.is_running())
            client.data.clear()
            client.data[inst_job.LOCK_KEY] = "old"
            self.assertTrue(inst_job.is_running())
            self.assertFalse(inst_job._acquire_all(client, "t", [inst_job._lock_key("ta")]))


class ScriptCheckTests(BaseTestCase):
    def test_a_draft_with_letters_of_another_script_is_refused(self):
        self.assertTrue(azure.script_ok("or", "ମୃତ ବ୍ୟକ୍ତି। 30 ଦିନ (ODK)"))   # own script, danda, digits, Latin
        self.assertFalse(azure.script_ok("or", "ଗର୍ଭফুল"))                      # Bengali letters inside Odia
        self.assertFalse(azure.script_ok("gu", "મૃતક মৃত"))
        self.assertTrue(azure.script_ok("hi", "मृतक। (ODK)"))
        self.assertTrue(azure.script_ok("kok", "मृत व्यक्ती। (ODK)"))          # Devanagari
        self.assertFalse(azure.script_ok("kok", "মৃত ব্যক্তি"))                 # Bengali rejected
        self.assertFalse(azure.script_ok("kok", "મૃતક"))                       # Gujarati rejected
        self.assertFalse(azure.script_ok("kok", "ಮೃತರು"))                      # Kannada rejected
        self.assertTrue(azure.script_ok("kha", "anything"))                     # not in the table
        self.assertTrue(azure.script_ok("hi-IN", "मृतक"))
        # New non-Latin script guards
        self.assertTrue(azure.script_ok("si", "මියගිය පුද්ගලයා"))
        self.assertFalse(azure.script_ok("si", "මියගිය இறந்த"))               # Tamil rejected
        self.assertFalse(azure.script_ok("si", "මියගිය मृतक"))               # Devanagari rejected
        self.assertTrue(azure.script_ok("th", "ผู้เสียชีวิต"))
        self.assertFalse(azure.script_ok("th", "ผู้เสียชีวิต ຜູ້ເສຍຊີວິດ"))     # Lao rejected
        self.assertTrue(azure.script_ok("lo", "ຜູ້ເສຍຊີວິດ"))
        self.assertFalse(azure.script_ok("lo", "ຜູ້ເສຍຊີວິດ ผู้เสียชีวิต"))     # Thai rejected
        self.assertTrue(azure.script_ok("my", "ကွယ်လွန်သူ"))
        self.assertFalse(azure.script_ok("my", "ကွယ်လွန်သူ ผู้เสียชีวิต"))      # Thai rejected
        self.assertFalse(azure.script_ok("my", "ကွယ်လွန်သူ मृतक"))            # Devanagari rejected
        for code in ("mai", "bho"):
            self.assertTrue(azure.script_ok(code, "मृत व्यक्ति"))
            self.assertFalse(azure.script_ok(code, "मृत ব্যক্তি"))             # Bengali rejected

    def test_new_13_locales_have_azure_code_and_language_name(self):
        new_13 = ("bho", "es", "fr", "id", "lo", "mai", "ms", "my", "ne", "pt", "si", "th", "vi")
        for code in new_13:
            self.assertEqual(inst_job.azure_code(code), code, code)
            self.assertIn(code, vertex.LANGUAGE_NAMES, code)

    def test_sw_fil_ceb_zu_af_codes_and_language_names(self):
        for code in ("af", "fil", "sw", "zu"):
            self.assertEqual(inst_job.azure_code(code), code, code)
            self.assertIn(code, vertex.LANGUAGE_NAMES, code)
        self.assertIsNone(inst_job.azure_code("ceb"))
        self.assertIn("ceb", vertex.LANGUAGE_NAMES)


class _AnthropicStatusErr(Exception):
    def __init__(self, status_code, message="secret-key-should-not-leak"):
        super().__init__(message)
        self.status_code = status_code


class AnthropicClientTests(BaseTestCase):
    def setUp(self):
        super().setUp()
        self.app.config["ANTHROPIC_API_KEY"] = "sk-ant-test-secret"
        anthropic_svc._last_request[0] = None
        anthropic_svc._client.cache_clear()
        patcher = mock.patch.object(anthropic_svc, "_sleep")
        self.sleep = patcher.start()
        self.addCleanup(patcher.stop)

    def test_happy_path_and_contexts_reach_prompt(self):
        prompts = []
        with mock.patch.object(
            anthropic_svc, "_generate", side_effect=lambda p, s=None: prompts.append(p) or echo_reply(p)
        ):
            out = anthropic_svc.translate_batch(["Head", "Name"], "sw", ["Relationship to head of household", "x"])
        self.assertEqual(out, ["[hi] Head", "[hi] Name"])
        self.assertIn("Relationship to head of household", prompts[0])
        self.assertIn("to Swahili", prompts[0])

    def test_markdown_fences_and_object_unwrapping(self):
        fenced = '```json\n[{"text": "[hi] a"}, {"translation": "[hi] b"}]\n```'
        with mock.patch.object(anthropic_svc, "_generate", return_value=fenced):
            self.assertEqual(anthropic_svc.translate_batch(["a", "b"], "fil"), ["[hi] a", "[hi] b"])

    def test_retry_on_429_5xx_and_connection_errors(self):
        import anthropic

        calls = []

        def gen(prompt, settings=None):
            calls.append(1)
            if len(calls) == 1:
                raise _AnthropicStatusErr(429)
            if len(calls) == 2:
                raise _AnthropicStatusErr(502)
            if len(calls) == 3:
                raise anthropic.APIConnectionError(request=mock.Mock())
            return echo_reply(prompt)

        with mock.patch.object(anthropic_svc, "_generate", side_effect=gen):
            self.assertEqual(anthropic_svc.translate_batch(["a"], "sw"), ["[hi] a"])
        self.assertEqual(len(calls), 4)
        waits = [c.args[0] for c in self.sleep.call_args_list]
        for backoff in (2, 4, 8):
            self.assertIn(backoff, waits)

    def test_auth_errors_fail_fast_without_echoing_key(self):
        for code in (401, 403, 400, 404):
            with mock.patch.object(anthropic_svc, "_generate", side_effect=_AnthropicStatusErr(code, "sk-ant-test-secret")) as gen:
                with self.assertRaises(azure.MachineTranslationError) as cm:
                    anthropic_svc.translate_batch(["a"], "sw")
            self.assertEqual(gen.call_count, 1)
            self.assertIn(str(code), str(cm.exception))
            self.assertNotIn("sk-ant-test-secret", str(cm.exception))

    def test_malformed_reply_splits_in_halves_and_single_fails(self):
        calls = []

        def gen(prompt, settings=None):
            items = json.loads(prompt.split("Items:\n", 1)[1])
            calls.append(len(items))
            return "not json" if len(items) == 4 else echo_reply(prompt)

        with mock.patch.object(anthropic_svc, "_generate", side_effect=gen):
            out = anthropic_svc.translate_batch(["a", "b", "c", "d"], "zu")
        self.assertEqual(out, ["[hi] a", "[hi] b", "[hi] c", "[hi] d"])
        self.assertEqual(calls, [4, 2, 2])

        with mock.patch.object(anthropic_svc, "_generate", return_value="not json"):
            with self.assertRaises(azure.MachineTranslationError):
                anthropic_svc.translate_batch(["a"], "zu")

    def test_not_configured(self):
        self.app.config["ANTHROPIC_API_KEY"] = ""
        self.assertFalse(anthropic_svc.is_configured())
        with self.assertRaisesRegex(azure.NotConfigured, "Anthropic Claude is not configured"):
            anthropic_svc.translate_batch(["a"], "af")

    def test_model_override_and_sdk_call_shape(self):
        seen = {}

        class _Messages:
            def create(_self, **kwargs):
                seen.update(kwargs)
                return mock.Mock(content=[mock.Mock(type="text", text=echo_reply(kwargs["messages"][0]["content"]))])

        with mock.patch.object(anthropic_svc, "_client", return_value=mock.Mock(messages=_Messages())):
            out = anthropic_svc.translate_batch(["Fever"], "ceb", settings={"model": "claude-custom-test"})
        self.assertEqual(out, ["[hi] Fever"])
        self.assertEqual(seen["model"], "claude-custom-test")
        self.assertEqual(seen["max_tokens"], 16384)
        self.assertEqual(seen["system"][0]["cache_control"], {"type": "ephemeral"})

        seen.clear()
        self.app.config["ANTHROPIC_TRANSLATION_MODEL"] = "claude-trans-cfg"
        with mock.patch.object(anthropic_svc, "_client", return_value=mock.Mock(messages=_Messages())):
            anthropic_svc.translate_batch(["Fever"], "ceb")
        self.assertEqual(seen["model"], "claude-trans-cfg")


class AnthropicRoutingAndOverridesTests(InstrumentBase):
    def setUp(self):
        super().setUp()
        from datetime import UTC, datetime

        from app.models.mas_instrument_locales import MasInstrumentLocales

        for code, name in (("ceb", "Cebuano"), ("fil", "Filipino")):
            if db.session.get(MasInstrumentLocales, (INSTRUMENT, code)) is None:
                db.session.add(MasInstrumentLocales(
                    instrument_code=INSTRUMENT, locale_code=code, language_name=name,
                    version=0, updated_at=datetime.now(UTC),
                ))
        db.session.commit()
        self.app.config["ANTHROPIC_API_KEY"] = "sk-ant-test"

    def test_provider_selection_and_override_validation(self):
        self.assertIs(azure.provider("anthropic"), anthropic_svc)
        azure.validate_overrides(provider="anthropic", model="claude-sonnet-5-5")
        with self.assertRaisesRegex(ValueError, "only to the vertex"):
            azure.validate_overrides(provider="anthropic", location="global")
        with self.assertRaisesRegex(ValueError, "only to the vertex"):
            azure.validate_overrides(provider="azure", model="m")

    def test_provider_code_handles_ceb_by_provider(self):
        self.assertIsNone(inst_job.provider_code("ceb", azure.provider("azure")))
        self.assertEqual(inst_job.provider_code("ceb", azure.provider("vertex")), "ceb")
        self.assertEqual(inst_job.provider_code("ceb", azure.provider("anthropic")), "ceb")
        self.assertIn("ceb", inst_job.supported_locales(INSTRUMENT, "anthropic"))
        self.assertNotIn("ceb", inst_job.supported_locales(INSTRUMENT, "azure"))

    def test_job_runs_ceb_on_anthropic_and_refuses_on_azure(self):
        from app.services.instrument_translation_service import InstrumentTranslationError

        with self.assertRaises(InstrumentTranslationError):
            inst_job.run(locales=["ceb"], overrides={"provider": "azure"})
        with mock.patch.object(
            anthropic_svc, "translate_chunks",
            side_effect=lambda t, lang, c=None, settings=None: iter([[f"[{lang}] {x}" for x in t]]),
        ):
            status = inst_job.run(locales=["ceb"], overrides={"provider": "anthropic"})
        self.assertEqual(status["provider"], "Anthropic Claude")
        self.assertEqual(status["results"]["ceb"]["created"], 5)

    def test_admin_route_validates_overrides_before_supported_locales(self):
        url = "/admin/api/instrument-translations/machine-translate"
        self._login(self.base_admin_id)
        h = self._csrf_headers()
        target = "app.tasks.instrument_translation_tasks.machine_translate_instrument.delay"
        with mock.patch(target) as delay:
            r = self.client.post(
                url,
                json={"locales": ["ceb"], "provider": "anthropic", "model": "claude-sonnet-5-5"},
                headers=h,
            )
            self.assertEqual(r.status_code, 202, r.get_json())
            delay.assert_called_once_with(
                ["ceb"], overrides={"provider": "anthropic", "model": "claude-sonnet-5-5"},
            )
            delay.reset_mock()
            self.assertEqual(
                self.client.post(url, json={"locales": ["ceb"], "provider": "azure"}, headers=h).status_code,
                400,
            )
            self.assertEqual(
                self.client.post(
                    url,
                    json={"locales": ["fil"], "provider": "anthropic", "location": "global"},
                    headers=h,
                ).status_code,
                400,
            )
            delay.assert_not_called()

    def test_cli_anthropic_dry_run_and_location_refusal(self):
        from app.commands.instrument_translations import instrument_translations_group

        runner = self.app.test_cli_runner()
        ok = runner.invoke(
            instrument_translations_group,
            ["machine-translate", "--provider", "anthropic", "--locale", "ceb", "--dry-run"],
        )
        self.assertEqual(ok.exit_code, 0, ok.output)
        self.assertIn("ceb: created=0, rejected=0, skipped=1, errors=0, would_create=5", ok.output)
        bad = runner.invoke(
            instrument_translations_group,
            ["machine-translate", "--provider", "anthropic", "--location", "global", "--dry-run"],
        )
        self.assertNotEqual(bad.exit_code, 0)
        self.assertIn("vertex", bad.output)
