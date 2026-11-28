"""ツールのテスト（LLMもAPIキーも使わない）。"""

import json

from app import tools


def test_glossary_ids_are_unique_and_related_links_exist():
    terms = tools.load_glossary()
    ids = [t["id"] for t in terms]
    assert len(ids) == len(set(ids))
    for t in terms:
        for r in t["related"]:
            assert r in ids, f"{t['id']} の related に存在しない id: {r}"


def test_search_finds_term_by_name_and_alias():
    for query in ["LoRA", "lora", "Low-Rank Adaptation"]:
        hits = json.loads(tools.search_glossary(query))
        assert hits[0]["term"] == "LoRA", query


def test_search_finds_course_specific_term():
    hits = json.loads(tools.search_glossary("lecNN-start"))
    assert hits[0]["term"] == "lecNN-start タグ"


def test_search_limits_number_of_results():
    hits = json.loads(tools.search_glossary("エージェント"))
    assert 1 <= len(hits) <= tools.MAX_RESULTS


def test_search_reports_not_found():
    assert "見つかりませんでした" in tools.search_glossary("存在しない用語xyz")


def test_lecture_summary():
    assert "エージェント" in tools.get_lecture_summary(3)
    assert "まだありません" in tools.get_lecture_summary(99)


def test_make_quiz_uses_a_term_from_the_requested_lecture():
    quiz = tools.make_quiz(1)
    lecture_terms = [term for term in tools.load_glossary() if term["lecture"] == 1]

    assert "問題:" in quiz
    assert "答え:" in quiz
    assert any(term["term"] in quiz and term["definition"] in quiz for term in lecture_terms)
    assert "用語集にありません" in tools.make_quiz(99)


def test_make_quiz_out_of_range_lists_available_lectures():
    """範囲外の回では、エラーの理由と、問題を作れる回の一覧を返す（宿題・実装）。"""
    available = sorted({term["lecture"] for term in tools.load_glossary()})

    for lecture in (99, 5):  # 存在しない回 / 実在するが用語集に用語がない回
        if lecture in available:
            continue
        message = tools.make_quiz(lecture)
        assert "用語集にありません" in message
        assert all(f"第{n}回" in message for n in available)

    message = tools.make_quiz(0)
    assert "1以上" in message
    assert "問題:" not in message


def test_default_question_of_lecture1_is_answerable_from_glossary():
    """第1回の既定の質問（app.ask）は、第3回のエージェントが用語集で正しく答えられること。"""
    from app.ask import DEFAULT_QUESTION

    assert "3レベル" in DEFAULT_QUESTION
    hits = json.loads(tools.search_glossary("3レベル"))
    assert hits[0]["term"] == "宿題の3レベル"
