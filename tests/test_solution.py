from src.agni.solution import format_summary, summarize_numbers


def test_summarize_numbers_basic_case() -> None:
    summary = summarize_numbers([10, 20, 30, 40])

    assert summary["count"] == 4
    assert summary["sum"] == 100
    assert summary["min"] == 10
    assert summary["max"] == 40
    assert summary["avg"] == 25


def test_format_summary_output() -> None:
    summary = summarize_numbers([1, 2, 3])

    assert (
        format_summary(summary)
        == "count=3\nsum=6\nmin=1\nmax=3\navg=2.00"
    )
