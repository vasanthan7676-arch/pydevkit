from pydevkit import analyze_log
from pydevkit.log_analyzer import analyze_log_text

SAMPLE = """\
2027-01-01 10:00:00 INFO Server started
2027-01-01 10:01:00 DEBUG Cache warmed
2027-01-01 10:02:00 WARNING Disk almost full
2027-01-01 10:03:00 ERROR Database connection failed
2027-01-01 10:04:00 ERROR Database connection failed
a line with no level
"""


def test_level_counts():
    result = analyze_log_text(SAMPLE)
    assert result["total_lines"] == 6
    assert result["level_counts"]["INFO"] == 1
    assert result["level_counts"]["WARNING"] == 1
    assert result["level_counts"]["ERROR"] == 2
    assert result["level_counts"]["UNKNOWN"] == 1
    assert result["error_count"] == 2


def test_warn_and_fatal_are_normalized():
    result = analyze_log_text("WARN careful\nFATAL it died\n")
    assert result["level_counts"] == {"WARNING": 1, "CRITICAL": 1}
    assert result["error_count"] == 1


def test_analyze_log_file(tmp_path):
    log = tmp_path / "app.log"
    log.write_text(SAMPLE, encoding="utf-8")
    result = analyze_log(log)
    assert result["error_count"] == 2
    assert result["most_common_errors"][0][1] == 1  # timestamps differ
